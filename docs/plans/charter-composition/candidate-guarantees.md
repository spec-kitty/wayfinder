---
title: Candidate guarantees for Charter composition
description: Candidate architectural guarantees and acceptance scenarios for preference-driven Charter composition, traced to the existing invariants, quality attributes and scenarios.
doc_status: draft
updated: 2026-12-03T00:00:00Z
type: Plan
kind: Reference
tags: [charter, composition, guarantees, acceptance, candidate]
related:
  - plans/charter-composition
  - architecture/invariants
  - architecture/quality-attributes
  - architecture/acceptance-scenarios
  - architecture/assurance
---

# Candidate guarantees for Charter composition

*Plan.* Design-session material: [index](./README.md).

These are **candidates for discussion**, numbered CG and CAS so that they are
not mistaken for entries in the registers
([invariants](../../architecture/invariants.md),
[quality attributes](../../architecture/quality-attributes.md),
[acceptance scenarios](../../architecture/acceptance-scenarios.md)). None is
proposed for those registers here. Wayfinder's principle "preserve guarantees,
not mechanisms" applies: each says what must hold, not how.

## Candidate guarantees

| # | Candidate guarantee | Why | Relates to |
|---|---|---|---|
| CG-1 | **A preference recorded as the human's came from the human.** An answer is recorded as human-expressed only if a human gave it or confirmed it. Anything an agent or a tool produced is recorded as detected, inferred or a default. | The trial's synthesised answers | INV-12; the authorisation-integrity candidate; ADR-0014 D-4 provenance |
| CG-2 | **Unanswered stays unanswered.** A question without a human answer keeps an explicit unanswered state. Deferring, declining, being undecided or asking for clarification is never read as an answer or as assent. | Airlock implication | AS-10; the authorisation-integrity candidate |
| CG-3 | **A candidate is not in force.** A candidate Charter can be inspected, checked and compared without changing what guidance resolution returns for any work. | Composing was activating in the trial (F-10) | INV-02; INV-13 |
| CG-4 | **Adoption is a recorded human act, bound to what was seen.** Adoption names who adopted, when, and exactly which candidate. A later change to the candidate is not covered by that adoption. | "An authorisation is bound to the decision and scope that were understood" ([assurance](../../architecture/assurance.md)) | INV-12; INV-13; QA-07; the authorisation-integrity candidate |
| CG-5 | **Nothing is activated without adoption.** Operational activation carries out an adoption and records which one. Activation that cannot name its adoption is refused or marked. | Activation "records what was chosen, never who chose it" (Rosetta R9) | INV-06; QA-07 |
| CG-6 | **Organisational constraints are applied, shown and not negotiable by answers.** A requirement or locked integrity level is shown as such. No answer loosens it, and it is never presented as the project's preference. | S3, S5 | Charter's requirement and integrity level; INV-06 |
| CG-7 | **Deterministic where it claims to be.** The same offering revision, project facts, constraints and answers select the same questions and the same eligible guidance. Judgement-based recommendation is labelled as such. | Reproducible interpretation (brief, B) | QA-07 |
| CG-8 | **Recommendations explain; they do not score.** A recommendation states what it serves, what it costs, its alternatives, the conflicts within it and the choices left open. Values are shown as trade-offs, not reduced to a single number that decides. | Proposal §4; "values make trade-offs visible but never decide them" (R8) | QA-11; the Airlock Problem |
| CG-9 | **Same semantics in every presentation.** A questionnaire, a form and a conversation over the same interview definition record answers of the same kinds and states. None requires a language model. | Brief, B | QA-11; QA-12 |
| CG-10 | **Discovery and composition leave the environment as they found it.** Reading the offering, being interviewed and composing a candidate write nothing outside the declared workspace, and change no global agent configuration, without explicit consent for that change. | The trial's O-1: skills and commands installed into the home folder, unrequested | QA-05; no register entry covers this yet ([CQ-10](./questions-and-approaches.md#questions)) |

Two candidates are deliberately **not** here:

- **"Every question must be answered."** That would turn elicitation into a
  gate, which is proceduralisation.
- **"Every activation needs an approval step."** INV-12 says Human in Charge is
  "authority, not a mandatory step". CG-4 and CG-5 bind activation to an
  adoption. They do not add a stop to every change.

## Candidate acceptance scenarios

Each would let someone observe that a guarantee holds. They are written as
observations, not test scripts.

| # | Scenario | Exercises |
|---|---|---|
| CAS-1 | A human answers some questions and leaves others "not decided yet". The candidate shows the answered ones as the human's and the rest as open, and no default is applied without being shown. | CG-1, CG-2 |
| CAS-2 | An agent facilitates an interview while the human is away. Afterwards, no answer record carries the human as its source, and nothing is in force. | CG-1, CG-3 |
| CAS-3 | A candidate Charter is composed and inspected. Resolving guidance for an action in that project returns the same result before and after. | CG-3 |
| CAS-4 | A human adopts a candidate, the candidate is then changed, and activation is attempted. The activation is refused or flagged as not covered by the adoption. | CG-4, CG-5 |
| CAS-5 | An organisation locks an artifact. The interview presents the related question as fixed by the organisation, with its source, and no answer can deactivate the artifact. | CG-6 |
| CAS-6 | The same inputs are composed twice, at different times. The selected questions and eligible guidance are identical, and any difference in recommendation is labelled as judgement. | CG-7 |
| CAS-7 | Two eligible ways of working pull in different directions. The candidate presents both with their trade-offs and the answers behind each, and leaves the choice open when the answers do not decide it. | CG-8 |
| CAS-8 | The same interview is completed once as a text file and once as a form. The recorded answers are the same in kind, state and content. | CG-9 |
| CAS-9 | Discovering the offering and composing a candidate on a clean machine leaves the home folder and global agent configuration unchanged. | CG-10 |
| CAS-10 | A non-software undertaking (S3, publishing) is composed without software-specific questions, and its organisational constraint is applied rather than asked. | CG-6; AS-01's spirit (non-software by configuration) |

## Scenarios from the charter interview

Added on 5 December 2026 from the [interview synthesis](./interview-insights.md),
and revised the same day after the intended composition semantics were
investigated. Each one names a capability gap the interview exposed, not a
mechanism.

| # | Scenario | Gap | Relates to |
|---|---|---|---|
| CAS-11 | A project adopts a paradigm and declines some artifacts the paradigm requires. The active charter shows the paradigm in force and the declined artifacts out, each with the human's reason. Resolution never delivers them through the paradigm. | Revised: the decline and its holding are supported by existing semantics (deny entries; local override of the paradigm). The remaining gap is the reason. | CG-1, CG-8; CQ-15 |
| CAS-12 | A project keeps a directive's purpose and declines one of its provisions through a local override. After the upstream directive is upgraded, the project sees what changed in the upstream artifact, and the declined provision stays declined. | Revised: a local override is not a fork; it keeps provenance and the upstream pack keeps upgrading. The remaining gap is drift visibility for the whole-artifact copy, and the absence of provision-level addressing. | CG-4; CQ-14, CQ-16 |
| CAS-13 | For an offered artifact that is not in force, a participant can tell which case applies: declined as not applicable, covered by a named local practice (inside or outside Charter), or not yet considered. | Unchanged: absence is ambiguous, and realisations outside Charter cannot be named | CG-3; CQ-15, CQ-17 |
| CAS-14 | A participant without Core, its CLI or a particular harness, including a person with no agentic tooling, discovers and reads the governance that applies to a project, with the reason each item applies. | Accessible consumption is not started; reads need a token and a call per item | CG-9; QA-11, QA-12; A3 direction |
| CAS-15 | Adopting or installing one capability installs no working-method prescription, and writes no records into a project or user scope that has not adopted the capability owning them, unless the human asks. | The trial's global installs (O-1) and `dispatch` writes (F-12) | CG-10; A13 direction |
| CAS-16 | A human adopts a Charter candidate and it is activated. Later, without the adopter's harness or Op ledger, anyone can establish who adopted which candidate and when, separately from the activation record. | No steward for adoption decisions (CQ-23) | CG-4, CG-5; QA-07; INV-13 |
| CAS-17 | After a pack update, the governance that applied to an earlier decision in an ongoing undertaking can be reconstructed. A fingerprint whose target is gone is reported as insufficient. | Historical provenance; no mechanism chosen, by design | D-07; the direction of 2026-12-01, section 3 |

CAS-15 concerns the intended capabilities. It proposes no remediation of the
legacy CLI; legacy release implications are considered separately.

## How these relate to what exists

- **Already held in part by Charter**, as evidence at `charter@5999af1`:
  - CG-6, through requirements, integrity levels and refusal codes;
  - parts of CG-7, through closure and refusals, which are deterministic;
  - CG-8's conflict half, through tension findings that offer options and never
    refuse.
- **Not held today:**
  - CG-3 and CG-5: there is no candidate state, and adoption is not distinct
    from activation;
  - CG-1 and CG-2: there is no interview model in the service;
  - CG-4: provenance of activation entries is left out;
  - CG-10.
- **Wayfinder register gaps this material exposes:**
  - Nothing covers environmental integrity or governance isolation, meaning
    side effects outside a workspace.
  - Nothing covers elicitation.

  Whether either belongs in the registers is for the session
  ([CQ-10](./questions-and-approaches.md#questions)).
