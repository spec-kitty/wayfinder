---
title: Charter composition - questions and alternative approaches
description: Unresolved design questions on preference-driven Charter composition, and three alternative approaches with their trade-offs, for the Architect and an adviser.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Plan
kind: Planning
tags: [charter, composition, open-questions, candidate]
related:
  - plans/charter-composition
  - plans/open-decisions
  - plans/discussion-agenda
---

# Charter composition: questions and alternative approaches

*Plan.* Design-session material: [index](./README.md).

## Questions

These questions bear on the design. Several may dissolve together:
"A single coherent conceptual decision may resolve several questions"
([design sessions](../../handbook/design-sessions.md)). Each says which side
would own the answer, following the brief: Wayfinder keeps the architectural
rationale, and Charter owns its ways of working and component design.

| # | Question | Why it matters | Bears on | Suggested owner (agent's reading of the brief) |
|---|---|---|---|---|
| CQ-1 | **What carries self-description?** Paradigms, packs, presets, or a new "way of working" concept? | Packs are units of distribution, not of meaning. The pack descriptor is deliberately closed and prose-free. Paradigms already explain why guidance belongs together. | [Discovery](./discovery-and-elicitation.md#where-self-description-could-live) | Charter, informed by the distinction Wayfinder keeps |
| CQ-2 | **Are pack-contributed interview fragments compatible with Charter ADR-0014 D-4's "No authored question bank"?** Is that ruling's scope the creed only? | Fragments are the proposal's way to avoid a central script, and the ruling seems to exclude them | [Discovery](./discovery-and-elicitation.md#a-tension-with-charters-existing-ruling) | Charter |
| CQ-3 | **Can value weights stay without becoming a ranking?** Charter ADR-0014 D-4 uses a 100-point budget with a rationale per value. The proposal asks not to reduce values to a simplistic numerical ranking. | Weights with rationales may be a way to express priority without deciding. A budget may also invite reading the numbers as scores. Charter ADR-0014 D-6 (the asymmetric matrix pair) is open in core's design. | [Reconciliation](./reconciliation.md#creeds-foundational-values-and-value-impacts) | Charter; the principle ("values never decide") is Wayfinder's to keep |
| CQ-4 | **Where does a candidate Charter live, and what is it?** A proposed activation held by the service, a document held by the client, or something reviewed like a pull request? | Today there is no candidate state, and "admin proposes" has no operation. A candidate must be inspectable without being in force. | CG-3 | Charter; the guarantee is Wayfinder's |
| CQ-5 | **When is confirming suggestions a meaningful act?** Confirming one inferred preference is clear. Accepting twenty suggested defaults at once may be the Airlock Problem again. | The difference between a choice and consent without an intelligible choice | CG-1, CG-2; [Airlock](../../architecture/assurance.md) | Shared: the principle is Wayfinder's, the interaction is Charter's |
| CQ-6 | **Does preference elicitation stand apart from composition?** If answers are a durable record, the same answers could serve recomposition after an offering changes. | Grouping it with composition (the complementary capabilities illustration) or separately changes what is stored and re-asked | [Terms](./terms-and-boundaries.md#complementary-capabilities) | Charter |
| CQ-7 | **Who may adopt, and can adoption be delegated?** Which human role adopts for a project, and for an organisation? Are Charter's `operator` role, Core's "operator" and Wayfinder's Human in Charge one concept or three (Rosetta Q37)? | Adoption is the authority-bearing act. Delegation scope is where authority substitution happens. | CG-4; D-12 (Wayfinder's own delegation question) | Wayfinder for the authority principle; Charter for the roles |
| CQ-8 | **Does a pack update change guidance in force without a new adoption?** (Charter open-questions row 35.) | If yes, adoption covers content nobody saw. If no, updates need a light way to be adopted. | CG-4; scenario S6 | Charter |
| CQ-9 | **Where is adoption recorded, given ADR-0033 and the Architect's direction?** ADR-0033 makes the local file the source of truth with write-through. The direction says the service is authoritative. | Adoption records need one authoritative home. This is the existing D-13 reconciliation, not settled here. | CG-4, CG-5; [D-13](../open-decisions.md) | Already raised with Charter |
| CQ-10 | **Do environmental integrity and governance isolation belong in Wayfinder's registers?** For example: "Governance for one project does not change the environment of others", and "no side effects outside the declared workspace without consent". | The trial's O-1 is the only record, and no register entry covers it. Legacy release implications are being considered separately. | CG-10 | Wayfinder (registers); the Architect |
| CQ-11 | **Are detected facts ever binding?** Detection can be wrong: the trial detected TypeScript from a site build. Today a language filter acts on configured languages. | Detection presented for confirmation is information; detection applied silently is a decision | CG-1; [discovery](./discovery-and-elicitation.md#kinds-of-answer) | Charter |
| CQ-12 | **Should questions reuse glossary term identity?** Reuse gives stable, pack-scoped ids and shared vocabulary for overlapping questions. It may also conflate vocabulary (what a word means) with preference (what someone wants). | Deduplicating fragments depends on it | [Discovery](./discovery-and-elicitation.md#overlap-between-fragments) | Charter |
| CQ-13 | **How would we know it helps?** A completed interview is not evidence of informed preference, and selected guidance may not change decisions (coherence synthesis: "untested"). | Procedural completion against intended effectiveness | [Research correlation](./research-correlation.md#procedural-completion-versus-intended-effectiveness); the [composition experiment](../composition-experiment.md) | Shared; observation, not a gate |

## Questions from the charter interview

Added on 5 December 2026 from the [interview synthesis](./interview-insights.md),
and revised the same day after the intended composition semantics were
investigated.

| # | Question | Bears on | Suggested owner (agent's reading of the brief) |
|---|---|---|---|
| CQ-14 | Should a local override of a guidance artifact be told when its upstream artifact changes, and should a `refines` relationship ever be able to satisfy a requirement on its target? (Revised. Answered in part: the service follows `refines` in its cascade and action context, beside the target, without replacing or satisfying it. Charter's glossary entry calling it "intended-but-dormant" describes the legacy source.) | P7, P8; CAS-12 | Charter |
| CQ-15 | Should a selection, decline or override carry a kind and a reason ("not applicable", "covered locally", "not yet considered")? If so, does it belong to the adoption record or to the activation? | P4, P5; CAS-11, CAS-13; CQ-9 | Charter; the principle is Wayfinder's |
| CQ-16 | Is the artifact the right unit of local override, or should single provisions be addressable? (Revised. Mainly a content-granularity matter: the packs could split bundled directives such as 044 and 045. Provision addressing would be a new capability.) | P8; CAS-12 | The packs first; Charter if needed |
| CQ-17 | Can Charter refer to an existing realisation outside Charter, such as ADR-0003 or CONTRIBUTING step 5, as meeting a practice? Inside Charter, a local override can already satisfy an offered artifact. | P2; CAS-13 | Shared |
| CQ-18 | Should a paradigm `require` guidance that is tactical or carries obligations, or only `suggest` it? (Revised. A content matter for the packs: a project can already re-author a paradigm's relationships by overriding it locally.) | P3; CAS-11 | The packs |
| CQ-19 | Charter ADR-0020 keeps the interview in Core, and the Architect's direction makes Charter consumable without Core. Who offers a standalone consumer the interview: Charter, a separate composer, or nobody? | CQ-6; Approach B | Charter, against the intended contract |
| CQ-20 | Do harness-native skills and commands belong to a capability's distribution, or only to Harness Adaptation after a human adopts the capability? | CAS-15; the Charter / Harness Adaptation line | Wayfinder (allocation), with Charter |
| CQ-21 | Does activating a pack put guidance from its `depends_on` closure in force beyond the artifacts it references? | Selective adoption | Charter and the packs |
| CQ-22 | Should the general form of independent adoption enter the README's founding text, or only the principles summary? | D1 in the synthesis | The Architect |
| CQ-23 | Where does a Charter adoption decision live: in Charter, as an Events event, or in the adopting project's own records? If several, which is authoritative? | CAS-16; CQ-9 | Wayfinder (allocation) |
| CQ-24 | Should QA-07 Observability tell operational traceability apart from knowledge provenance and decision traceability? Or should it stay one attribute, with the decision part backed by more than INV-04? | Synthesis §3 | Wayfinder; the Architect |
| CQ-25 | What standing has a Wayfinder claim that rests on an operational record nobody else can retrieve, such as a session transcript? | Synthesis §3; the trial's limits | Wayfinder |
| CQ-26 | Can the Events `DecisionPoint` contract, with its actor, authority role and rationale, express a Charter adoption, or is it scoped to Mission decisions? | CQ-23 | Events and Charter |

## Three alternative approaches

These are approaches, not proposals. They are not exclusive. Each is described
by what it reuses, what it adds, and what it costs.

### Approach A: extend the activation model

The service gains the candidate. Interview definitions become a pack artifact
kind in the Charter Reference Graph, linked to the guidance they bear on and to
glossary terms. The service holds answer records and candidate activations,
checks them with the existing closure and refusals, and promotes a candidate to
the active charter through a recorded adoption.

- **Reuses:** closure, refusal codes, tension findings, the graph, glossary
  ids, ADR-0014 D-4 provenance.
- **Adds:** an interview artifact kind; answer records; a candidate state; an
  adoption operation with provenance.
- **Gains:** one authority for what is proposed, adopted and in force.
  Candidates can be inspected through the same effective reads, in a preview
  mode. Provenance lives in one place.
- **Costs:**
  - It grows a service that has "no interview model" by design (ADR-0020:
    "Core owns the interview").
  - It meets ADR-0014 D-4's "no authored question bank" head on.
  - A candidate state complicates "one active charter per project" and the
    write-through of ADR-0033.

### Approach B: a composer beside the service

Packs carry self-description and interview fragments as authored content. A
separate composer interprets them: a CLI, a form, an agent harness, or several.
It records answers, and produces a candidate document. The service gains only
what composition cannot do without it: a way to check a candidate without
activating it, and an adoption record when the candidate is registered.

- **Reuses:** the service's checks; the existing write as activation.
- **Adds:** a check-without-activating read; an adoption record on
  registration; a composer capability, which Core or another client could hold.
- **Gains:**
  - It keeps the service small.
  - Several presentations are natural (CG-9), and a language model stays
    optional.
  - It fits ADR-0020's allocation of the interview to the client side.
- **Costs:**
  - Different composers may interpret the same answers differently, which puts
    CG-7 at risk unless the interpretation itself is specified.
  - Answer records live outside the service, so their provenance is only as
    good as each composer's.
  - The trial ran one such composer (the Legacy CLI with an agent) and showed
    how far it can drift.

### Approach C: description first, with minimal elicitation

Invest first in self-describing ways of working: described paradigms and
presets, comparable by purpose, values, applicability, assumptions and
trade-offs. Elicitation is reduced to choosing among them with explicit facets,
plus the organisation's constraints, plus confirmed facts. Adoption is choosing
a described way of working, with any adjustments recorded.

- **Reuses:** presets as named, chosen sets; paradigms as orientation;
  requirements as constraints.
- **Adds:** structured self-description, and the adoption record.
- **Gains:**
  - It is the smallest new concept.
  - It is consistent with "no authored question bank".
  - It addresses "125 unlabelled bowls" directly.
  - Recommendation matters less, because people can see and compare.
- **Costs:**
  - Configurable preferences such as review depth or formality have no home.
  - Presets may harden into products.
  - Fine-grained composition still needs another path.
  - It does not by itself provide a candidate state (CQ-4).

### Set side by side

| | A: extend activation | B: composer beside | C: description first |
|---|---|---|---|
| Candidate inspectable, not in force (CG-3) | In the service | Needs a check-without-activating read | Not addressed by itself |
| Adoption recorded (CG-4, CG-5) | In the service | On registration | On choosing |
| Deterministic interpretation (CG-7) | One interpreter | At risk across composers | Little interpretation needed |
| Works without a language model (CG-9) | Yes | Yes, if a composer is a form or file | Yes |
| New concepts | Most | Some | Fewest |
| Fits existing Charter rulings | Strains ADR-0020 and ADR-0014 D-4 | Fits ADR-0020 | Fits ADR-0014 D-4 |
| Configurable preferences | Yes | Yes | No |

The approaches are not ranked here. Which guarantees matter most, and which
existing rulings should bend, are the session's choices.
