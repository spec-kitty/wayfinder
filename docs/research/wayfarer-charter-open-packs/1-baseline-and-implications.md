---
title: "Wayfarer, page 1: baseline and implications"
description: "What the reference asks of the Charter domain, what Charter and Open Packs are at the pinned revisions, where the two meet, and what follows for each component."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs]
related:
  - research/wayfarer-charter-open-packs
  - architecture/domain/charter-domain
  - architecture/domain/contextual-governance
  - architecture/domain/collaboration-catalogue
  - architecture/logical-architecture
---

# Wayfarer, page 1: baseline and implications

> [!NOTE]
> **Design preparation, kept as research.** See the
> [record](./README.md) for the commission, the revisions used and the
> limits. Each statement below is marked **Observation** (read from a
> source, with the source), **Interpretation** (this session's reading) or
> **Hypothesis** (unsourced or untested). Recommendations are on
> [page 3](./3-decisions-for-the-architect.md).

Short names for sources: *Charter* is `spec-kitty/spec-kitty-charter` at
`914d0e6`; *Open Packs* is `spec-kitty/spec-kitty-open-packs` at `f3349a7`;
paths under those names are in those repositories. *ROS* is
[Rosetta's synthesis](../operation-rosetta/00-synthesis.md) (Charter at
`acb4b140b`, Open Packs at `f608be11b`). *HT-G* is
[Hidden Treasure's governance evidence](../hidden-treasure/existing-capabilities-governance-and-events.md)
(Charter at `3c2d7f6a6e`, Open Packs at `f3349a75a4`). *FA5* is the
[First Assembly synthesis](../first-assembly/5-synthesis.md). *CS-A* is
[Crime Scene's Charter addendum](../crime-scene/charter-addendum.md)
(Charter at `174a07290`).

## 1. The baseline

What the reference at `5722e8f` asks, sorted by standing. This is a
reading aid; the pages linked are the reference.

### Decided

| | Statement | Where |
|---|---|---|
| B-1 | Charter stays useful on its own, to "any client, agent or human", with the test a scenario and not a feature list. | [Charter domain](../../architecture/domain/charter-domain.md#purpose-and-scope) |
| B-2 | Offering, Charter and Activation are three things. Selecting puts nothing in force. Selection is decision support. | [Offering, selection and activation](../../architecture/domain/charter-domain.md#offering-selection-and-activation) |
| B-3 | Governance is contextual and not solely a property of a profile. Work is governed whatever coordinates it. | [Contexts that govern work](../../architecture/domain/contextual-governance.md#contexts-that-govern-work) |
| B-4 | Combining expectations from several contexts belongs within the Charter problem space. Five things are distinguished: applicability, normative strength, compatibility and conflict, authority to establish or relax, and resolution or referral. Neither "most restrictive wins" nor "most specific wins" is universal. An unresolved conflict is surfaced. | [Establishing what applies](../../architecture/domain/contextual-governance.md#establishing-what-applies) |
| B-5 | Applicability is not compliance. Charter expresses expected adherence; others observe and respond. Desirability, obligation and enforcement are kept apart. | [Proportionate enforcement](../../architecture/domain/charter-domain.md#proportionate-enforcement) |
| B-6 | Charter says the *kind* of authority a rule requires; the organisational domain says who holds it. | [Three responsibilities](../../architecture/domain/contextual-governance.md#three-responsibilities) |
| B-7 | A Mission Type is a reusable recipe, never a prerequisite for work; advisory unless governance requires it. | [Mission Types](../../architecture/domain/undertakings-and-coordination.md#mission-types) |
| B-8 | The Charter service is the intended authority for what is in force; a local copy never competes. Intended authority transfers no operational authority until an authorised transition. | [Authority and local copies](../../architecture/domain/charter-domain.md#authority-and-local-copies) |
| B-9 | Governance is live. Being able to say what applied earlier is a second capability beside it; a fingerprint is not enough unless what it names stays retrievable. Revision selection is a governance concern. No reconstruction mechanism is to be chosen prematurely. | [Live governance and historical provenance](../../architecture/domain/charter-domain.md#live-governance-and-historical-provenance) |
| B-10 | A component owns its technical contract; a domain responsibility owns the meaning the contract expresses. A consumer adapts to an intended, governed contract, and may show that the contract has a real defect. | [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md), [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md) |
| B-11 | Verification and enforcement may be provided by external actors and systems; a practice met elsewhere needs to be able to say so. | [External controls](../../architecture/domain/charter-domain.md#external-controls) |

### Candidate

| | Statement | Where |
|---|---|---|
| B-12 | "What applies here?" has three answers: *these apply*, *nothing applies*, *not established*. "Could not ask" is none of them. | [Rules of combination](../../architecture/domain/contextual-governance.md#rules-of-combination) |
| B-13 | To be combined at all, an item carries its source and its force. Force belongs to the item and the authority behind it, not to its position among contexts. Six rules of combination, from one scenario. | Same |
| B-14 | The answer is obtained when work is stated and when each attempt starts. The attempt and any acceptance keep a reference that names the revision of the governing content, not the text. | Same; [asking what applies](../../architecture/domain/collaboration-catalogue.md#2-asking-what-applies) |
| B-15 | *Establishing what applies* and *delivering guidance to the performer* are two responsibilities that may be carried together; the neutral answer must exist without its native form. | [Logical architecture](../../architecture/logical-architecture.md#carried-together-and-not-fused) |
| B-16 | Charter holds and offers recipes; recipes and binding governance behave as one responsibility with a rule per kind. | [Charter domain](../../architecture/domain/charter-domain.md#purpose-and-scope) |
| B-17 | The composition exchanges X-36 to X-46: interview definition, candidate Charter, recommendations, tension explanation, reassessment notice, selection decision, value declaration. | [Charter composition exchanges](../../architecture/domain/charter-domain.md#charter-composition-exchanges) |

### Open on the worklist

- Whether the Charter service's design is the intended Charter contract,
  and where that contract is described
  ([the contracts Core adapts to](../../plans/open-decisions.md#the-contracts-core-adapts-to)).
- Whether recipes and binding governance are one responsibility
  ([recipes and binding governance](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter)).
- Whether the rules of combination stand; whether the terms of an
  Undertaking bind; what applies where nothing was selected
  ([how expectations combine](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine)).
- Left to solution design: which repository carries which responsibility,
  which consumer integrates first, who maintains local copies, activation
  per context, how a practice says it is met elsewhere, how expectations
  reach an actor invoked directly.

### What First Assembly added that bears here

**Observation.** First Assembly allocated nothing to a repository. Of the
existing governance capabilities it read: pack pin and digests *retain*;
layered composition *retain*, "not a universal rule"; resolution, delivery,
change and reconstruction *adapt* ("the answer carries a reference and
force per item; delivery per attempt; three answers kept apart; the
reference travels with the work"); the service's revision and fingerprint
*compose*, "as intended authority only"; recipe definitions and gates
*adapt* ("per state the shared fact it establishes; per guard its force").
It says of itself that "force per item is not carried by anything that
exists" and that the packs "get two requirements"
(FA5, [section 2h](../first-assembly/5-synthesis.md#2h-realisation-and-alternatives)
and section 4). These verdicts are Candidate advice.

## 2. Charter at `914d0e6`

**Observation**, each with its source.

| | What is there | Source |
|---|---|---|
| C-1 | A Java service on an OpenAPI 3.1 contract, `0.2.0-SNAPSHOT`, 71 paths in two trees (`/packs/…` and `/activations/…`). Two contracts versioned apart (charter and packs). Only release candidates exist. | Charter `contracts/charter/openapi.yaml`, `contracts/charter/paths/`; `docs/api/compatibility.md` (survey) |
| C-2 | The repository's own status text is stale ("No code lives here yet"); its decision records and the delivery plan of 1 December are the as-built record. | Charter `docs/README.md` (survey); relayed by the Charter triage session |
| C-3 | Core is not a consumer: "Until the service is incorporated into core, core is not a consumer of the service or its contract". | Charter `.kittify/charter/charter.md` (survey); HT-G headline 1 |
| C-4 | **The read that says what governs work is keyed by Mission Type and action**: `GET /activations/{activationId}/missionTypes/{missionType}/actions/{action}/context`. Each item says through which part it applies: `action`, `mission_type` or `project`. An activation-wide artefact listing and a role-keyed profile selection also exist. No read takes a description of work that follows no recipe. | Charter `contracts/charter/paths/activations_activationId_missionTypes_missionType_actions_action_context.yaml`, `schemas/EffectiveActionContext.yaml` (read directly) |
| C-5 | **An item of the answer carries** kind, id, pack, level, state, `required`, `policy`, reason and `appliesThrough`. The answer carries the activation's `revision`, a `governanceFingerprint` over the packs of its closure, the tensions in force and a report of what was skipped. | Charter `contracts/charter/schemas/EffectiveContextArtifact.yaml`, `EffectiveActionContext.yaml` (read directly) |
| C-6 | **`enforcement` is not on the item.** It is on the directive's own schema, one further read away, and for directives only. In the service's main sources the word occurs only under `service/packs` (domain, storage, API), not in the activation or resolution modules. | Charter `contracts/charter/schemas/Directive.yaml`; search of `service/**/main` (done directly). Consistent with CS-A at `174a07290`: "stored, never read by resolution" |
| C-7 | `required` is true "when a governing preset requires it or a pack locks it": it says a selection may not be dropped. `policy` is the pack's mutability level (`open`, `extendable`, `locked`). Neither states how strongly the item bears on the work. | Charter `contracts/charter/schemas/EffectiveContextArtifact.yaml`, `ArtifactPolicy.yaml` (read directly) |
| C-8 | Failure and absence are told apart to a degree: unknown Mission Type or action is a 404; a Mission Type not in force answers an empty context and says so; an offering that cannot be read or a closure that cannot merge is a 500; a tension "never refuses a read or a write". | The same path file; `schemas/ActivationTensions.yaml` (read directly) |
| C-9 | Contexts are three fixed levels, `built-in`, `org`, `project`, merged in that order; the winning level's version is the one in force. One Active Charter per project. | Charter `contracts/charter/schemas/PackLevel.yaml`; `docs/glossary/charter/README.md` line 60 (read directly) |
| C-10 | The activation document holds `packs`, `selected`, `deactivated` and `languages` (programming languages). The activation schemas carry no actor, approver or basis of authority. Access is one bearer token per worktree. | Charter `contracts/charter/schemas/ActivationConfig.yaml`, `Activation*.yaml` (read directly); HT-G headline 7 |
| C-11 | There is no selected-but-not-in-force state. Writes have a dry run. | [Composition reconciliation](../../plans/charter-composition/reconciliation.md); Charter ADR-0081 (title and description read directly) |
| C-12 | ADR-0084 (accepted 5 December 2026): "The service's stored activation document is the authoritative active charter"; a local copy is optional. ADR-0085 (same day): governance is live; a deliberate version pin is an operator's choice; "The service as built does not yet honor this"; "what applied to earlier work can be cited but not reconstructed". Both cite the Architect's direction of 1 December. | Charter `docs/adr/0084-…md`, `0085-…md` (read directly) |
| C-13 | Charter's own glossary still defines the Active Charter as "The project's local `activation.yaml` is the source of truth". | Charter `docs/glossary/charter/README.md` line 60 (read directly) |
| C-14 | A separate read renders a step's prompt; others select a profile for a role or a step and recommend a model for a task type. | Charter `contracts/charter/paths/…_prompt.yaml`, `…_profile-selection.yaml`, `…_model-recommendation.yaml` (listed directly); ADR-0078, ADR-0080 (survey) |
| C-15 | The contract is not an event producer; a change is noticed by a changed fingerprint or ETag, and a pack registration reports the activations it affects. | Charter `README.md`, ADR-0085 context (read directly); survey |
| C-16 | Values, creeds and impact annotations are decided and not built; tension is built. | Charter first-light reconnaissance synthesis (survey); ROS section 1 item 10 |
| C-17 | A whole-pack checker runs as one jar "with no service to build or start". | Charter `docs/guides/check-packs.md` (survey) |
| C-18 | Software-specific fixtures in the packs contract: six `builtin:` guard names (among them `spec-kitty-pre-review`), skills that expand to a `spec-kitty` command line, `languages` as programming languages. | Charter `contracts/packs/schemas/guard.schema.json`, `skill.schema.json`, `contracts/charter/schemas/LanguageToken.yaml` (read directly) |
| C-19 | One malformed pack makes the whole offering unreadable; recorded as an open question in Charter. | [Dependencies](../../plans/charter-integration-dependencies.md#a-known-limitation); Charter `docs/plans/open-questions.md` row 36 (survey) |
| C-20 | Charter's delivery plan has six slices. M4 "A composed charter for the undertaking" waits on the Architect for its content (decision A2); M6 "First automated integration" waits on the Architect for the first consumer (A1, Wayfinder's D-14). | Charter `docs/plans/charter-delivery-2026-12-01.md` sections 2, 3 and 6 (headings and decision table read directly) |

## 3. Open Packs at `f3349a7`

**Observation**, each with its source.

| | What is there | Source |
|---|---|---|
| P-1 | A stated division: content, presets and guides here; schemas, structure, validation, resolution, the relationship graph and activation in Charter. "This repository aligns to the charter (spec-kitty-charter), not to spec-kitty core." | Open Packs `docs/architecture/vision.md`, `AGENTS.md` (survey) |
| P-2 | Nineteen packs: seven at level `built-in` (a content-free distribution pack and six members), twelve at level `org`, none at `project`. No released version; "Nothing here is versioned for production use yet." | Open Packs `packs/*/pack.yaml`, `README.md` (survey) |
| P-3 | **Declared force**: 63 directive files; `enforcement: required` in 50, `lenient-adherence` in 10, `advisory` in 3; 19 carry `explicit_allowances`. | Counted directly over `packs/**/*.directive.yaml` |
| P-4 | A relayed interim finding of the content review: several `required` directives are preferences or personas; the `default` preset makes every built-in artefact effective. Its count (47 of 63) differs from P-3; the difference is not reconciled here. | Relayed by the dispatcher, 12 December 2026; not verified here |
| P-5 | The `minimal` preset activates directives 001, 010, 024, 028 and 030. It does not activate `DIRECTIVE_056`, whose own scope says "Where other doctrine contradicts it, this directive prevails." | Open Packs `packs/built-in/presets/minimal.yaml`, `packs/foundation/directives/056-purpose-before-proxy.directive.yaml` line 11 (read directly) |
| P-6 | Applicability is authored as graph edges: 331 `scope` edges, 646 `suggests`, 506 `requires`, 6 `tension`. A directive's own `scope` field is prose. | Counted by the survey over the graph files |
| P-7 | Mission Types are pack artefacts (`software-dev`, `plan`, `research`, `documentation`, `qa`, `cave-dev`); `foundation` also ships guards, lifecycles and routing catalogues. Other packs contribute steps to another pack's Mission Type. | Open Packs `packs/foundation/`, `packs/spdd/missions/software-dev` (survey) |
| P-8 | Content is software engineering throughout. `writing` and `planning-analysis` are the least specific and still sit in a software-project frame. No pack for work outside software exists or is proposed. | Survey, section 7; Open Packs `docs/packs/catalog-proposal.md` |
| P-9 | Packs are plain YAML and Markdown under a permissive licence. Generated pages per pack and a documentation site exist. Composition, activation and step-scoped context exist only through Charter or the CLI. | Open Packs `README.md`, `docs/packs/`, `docs/architecture/overview.md` (survey) |
| P-10 | `packs/internal` is the project's own governance for its contributors, "never shipped to consumers", kept beside the public packs and registered for this repository's own use. | Open Packs `packs/internal/README.md` (survey) |
| P-11 | The two repositories pin each other by commit, each behind the other's head: Open Packs proves its packs against Charter `acb4b140`, with no release tag; Charter fetches packs at Open Packs `1692a3b1`. | Open Packs `charter.lock.yaml` (read directly); Charter `packs/open-packs.lock.yaml` (survey) |
| P-12 | *Dated.* Core pins an older, monolithic `built-in` and cannot load the head content. | HT-G headline 3, at the same Open Packs revision; not re-checked |

## 4. Where the two meet the baseline

**Interpretation.** One row per collaboration the reference describes,
against what was observed.

| Exchange in the reference | Nearest thing as built | Fit |
|---|---|---|
| X-29 "What applies to this work, here, now?" | The action-context read (C-4) | The question can be asked without invoking work. It cannot be asked without naming a recipe and one of its actions. For work that follows no recipe the asker either borrows a Mission Type as an address or takes the activation-wide list, which is not narrowed to the work. |
| X-16 the answer, "with its source and its force" | Items with pack, level, reason and `appliesThrough` (C-5) | Source: carried. Force: not carried (C-6, C-7). An asker cannot tell from the answer what binds and what advises. |
| The three answers (B-12) | 200 with items; 200 empty with a named reason; 404; 500 (C-8) | *These apply* and *nothing applies* can be told apart, and "could not ask" is a failure, not an empty answer. *Not established* has no counterpart: an authored tension is reported and nothing is ever withheld on its account. |
| A reference naming the revision (B-14) | `revision` and `governanceFingerprint` (C-5) | The reference exists and ties the answer to the document and the packs. What it names is not retrievable after an update (C-12). |
| X-19 resolution diagnostics | `reason`, the skipped report, `appliesThrough`, tensions with their reconcilers | Strong. This is the most complete part. |
| X-30 change to governance in force, "an authorised decision" | A write of the activation document (C-10) | The change is recorded; whose decision it was, and on what basis, is not. |
| X-44 selection, apart from activation (B-2) | None; a dry run of a write (C-11) | No carrier for a Charter that is selected and inspectable but not in force. |
| X-31 offering revision | Pack registration, reporting affected activations (C-15) | Fits. |
| X-17, X-18 a definition or the governance in force changed | A changed fingerprint or ETag, seen by whoever asks again (C-15) | A change can be noticed. *What* changed is not said, and nobody is told. |
| X-36 to X-43, X-45, X-46 composing with values | Tension built; values, creeds, interview and candidate not (C-16) | Mostly absent, by Charter's own record. |
| Delivering guidance, apart from the neutral answer (B-15) | The context read and the prompt read are two reads (C-14) | Fits the separation. Whether profile selection and model recommendation belong with Charter is not settled by the reference. |
| Contexts and combination (B-3, B-4) | Three ordered levels and a winner (C-9) | One realisation of rules 2 and 6 where contexts are layered, as the reference already says. The Undertaking, the place of work and anything outside packs are not contexts here. |
| Recipes (B-7, B-16) | `mission_type` is one activatable kind among thirteen | Fits "one responsibility". The update rule is the same for a style hint and a running recipe (HT-G; [worklist](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter)). |

## 5. What follows

### 5.1 Independent utility

**Interpretation.** The reference's test is a scenario: can a person or an
agent, with nothing else, reach a goal of their own or learn how to (B-1)?
Three separate utilities are present, and they are not equally reachable.

- *Checking a pack* is reachable today with one jar and no service (C-17).
- *Reading ways of working* is reachable today in Open Packs as files and
  generated pages (P-9), for a reader who can cope with nineteen packs of
  software doctrine and a declared force that is mostly `required` (P-3).
- *Asking what applies* needs a running service, a token, registered packs,
  an activation and a Mission Type to address (C-4, C-10;
  [dependencies](../../plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter)).

**Interpretation.** The reference also says that "establishing what applies
is not a component" and that a person who has read the rules has
established it. Read with the Wayfinder example on the Charter domain page,
a Charter that is *a page a person can read* is a legitimate realisation.
Neither component produces one: there is a page per pack and none per
selected Charter.

**Hypothesis.** The resolution that the service performs is a function of
three inputs: the packs, the activation document and the question. If that
is so, it could be offered without the register and without a daemon, in
the way the checker already is. This was not verified in the sources.

### 5.2 Collaborative responsibilities

**Interpretation.** The reference puts force with "whoever adopted the
item" (B-13,
[logical architecture](../../architecture/logical-architecture.md#the-responsibilities)).
Three parties then have three different things to say about one practice:

| Party | Can say | Says it today through |
|---|---|---|
| The author of the practice (Open Packs) | What adherence the practice is designed for, when it applies, how it goes wrong | `enforcement`, `scope` prose, `scope` edges, `explicit_allowances` |
| Whoever adopts it for a context (an authority the organisation locates) | That it binds here, or advises here, and what may relax it | A preset's `must_have`, a pack lock, a selection; with no name attached |
| The domain that resolves (Charter) | What applies to this work, with each item's source and adopted force | The context read, without force |

Open Packs' own decision record is titled "directive enforcement is a
pack-supplied default" (Open Packs ADR `2026-11-18-1`, title only; the
body was not read). **Interpretation:** that title and the reference agree.
The author proposes; adoption decides. What is missing is the place where
adoption states force, and its arrival in the answer.

**Interpretation.** Until then two faults compound. The author's default is
inflated (P-3, P-4), and it is inert (C-6). Fixing either alone makes
things worse for a while: carrying today's values into the answer would
tell every asker that nearly everything binds.

**Observation.** `DIRECTIVE_056` claims in its own text to prevail over
other doctrine, and a shipped preset does not activate it (P-5).
**Interpretation:** precedence stated by an item about itself has no
standing under rule 6 of the Candidate rules, where only whoever made
something binding may relax it, and no carrier in the model. In Wayfinder
the same directive prevails because the Architect directed it
([source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)),
which is adoption by an authority. The pack has only the sentence.

### 5.3 Capability boundaries

**Interpretation**, against the exclusions on the Charter domain page.

- *Who holds authority.* Charter rightly models no organisation. But the
  reference asks it to name the *kind* of authority a rule requires (B-6),
  and to treat activation as an authorised decision. No carrier exists for
  either (C-10). The gap is small: a kind on a rule, and an attributable
  basis on a change.
- *Enforcement.* Guards and lifecycles ship as pack content and six guard
  names are fixed in the packs contract (C-18, P-7). As recipe
  configuration that a coordinating tool interprets, this sits within "a
  recipe supplies configuration". The fixed names tie the contract to one
  tool's mechanisms.
- *Delivery and execution.* Prompt assembly, profile selection and model
  recommendation (C-14) go beyond saying what applies. The reference
  allows establishing and delivering to be carried together and has not
  drawn the line ("let the experiment show"). No fault is claimed. It
  matters for independent utility: a client that only wants the answer
  should not need the rest.
- *Contexts.* "One active charter per project; there is no separate
  per-mission charter" (C-9, C-13) is a decision inside Charter that the
  reference leaves to solution design (activation per context) and that
  the Candidate "the Undertaking is itself a context" would press on.

### 5.4 Semantic contracts

**Interpretation.** By ADR-0006 the OpenAPI contract is Charter's to own,
and the meaning of *what applies*, *force*, *in force* and *selected* is
the Charter domain's, stated in Wayfinder. The table in section 4 is in
effect a first conformance reading of the technical contract against the
semantic one. Two things about it:

- The semantic contract it was read against is itself mostly Candidate
  (B-12 to B-17). Charter cannot be said to fall short of something not
  yet decided.
- The worklist's alternative "take the Charter service's published
  contract as the intended one" would, read literally, make the recipe-keyed
  question, the absent force and the three fixed levels part of the
  intended contract, and every difference Core's to close.

### 5.5 Evolutionary opportunities

**Interpretation.** Things that exist and could carry more than they do:

1. The contract is at 0.x with a stated rule for breaking changes, and
   Charter has "additive contract sets" (ADR-0009, title only). Additions
   to the answer are cheap now and dearer after 1.0.
2. `appliesThrough` already names the part of the rule that made an item
   apply. It is the natural place for further ways of applying.
3. The dry run of a write is most of a candidate Charter (C-11).
4. Packs are addressed by Git reference and tree digest (P-2, P-11;
   FA5 "retain"). That is a witness that survives the service.
5. Presets with `must_have` are an existing place where adoption states
   force (P-3, section 5.2).
6. The generated page per pack shows that rendering from source is
   routine in Open Packs; a page per selected Charter is the same
   technique on a different input.
7. Charter's M4 slice and the manual composition experiment are a ready
   occasion for a first Charter outside software (C-20, P-8).
