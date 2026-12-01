---
title: "R8: Creeds, values and contextual judgement"
description: Historical research report on values, creeds, ethos and tension in the existing Charter ecosystem, and which mechanisms inform judgement and which decide.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 9
  label: "R8 Creeds, values, judgement"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R8 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R8: Creeds, values and contextual judgement

Operation Rosetta, researcher R8. Read-only reconnaissance. Research evidence, not architecture.

Short references: `charter` = spec-kitty-charter@acb4b140b, `packs` = spec-kitty-open-packs@f608be11b,
`core` = spec-kitty@5b8f2318c, `quickstart` = quickstart@141d273c7, `wayfinder` = wayfinder@0c1b32965.

## 1. Scope and revisions inspected

Files actually read (in full or the cited ranges):

- **charter, decision records:** `docs/adr/0014` (full), `0028` (full), `0045` (full), `0067` (decisions 1 to 7),
  `0080` (decision headings 1 to 12); grep-level reads of `0020`, `0031`, `0032`, `0053`, `0054`, `0059`, `0077`.
- **charter, design documents:** `docs/context/conceptual-model.md` (guiding principles, paradigms, relationships,
  selection order, ethos, values and creeds, open questions, appendix A); `docs/architecture/logical-model.md`
  (class diagram, relations table rows, "Values and value impacts"); `docs/glossary/charter/README.md` and
  `docs/glossary/governance/README.md` (entries for creed, ethos, value, value impact, tension, reconciler,
  unreconciled tension, paradigm, paradigm principles, paradigm test, directive, guard, guideline).
- **charter, contracts:** `contracts/packs/schemas/{agent-profile,paradigm,directive,charter,tactic,policy}.schema.json`
  (property lists), `graph-shard` / `org-fragment` relation enums; `contracts/charter/schemas/{TensionFinding,
  ContextTension,EffectiveActionContext,EffectiveContextArtifact}.yaml`; `contracts/charter/scenarios/tensions.feature`
  (cases 1 to 3), `paradigms.feature:125-150`.
- **charter, service (Java):** `service/packs/.../application/TensionsInForce.java` (header),
  `service/packs/.../domain/Directive.java:28-44`, `Enforcement.java` usages; repo-wide greps for
  `creed|ethos|AMMERSE|impacts|lattice`.
- **packs:** `packs/foundation/directive.graph.yaml`, `procedure.graph.yaml`, `paradigm.graph.yaml` (tension,
  reconciles_tension and paradigm edges); `directives/reconcile-change-scope-tensions.directive.yaml`;
  `procedures/change-scope-tension-resolution.procedure.yaml`; `paradigms/trunk-based.paradigm.yaml`;
  `packs/architecture/tactics/analysis/ammerse-impact-analysis.tactic.yaml`; repo-wide greps.
- **core:** `src/charter/activation/consistency_check.py` (tension scan, enforcement lattice),
  `src/charter/offering/drg/query.py:124-181`, `drg/models.py` (Relation enum),
  `action_governance_bundle.py:140-215`, `src/specify_cli/cli/commands/charter/activate.py:629-668`,
  `offering/directives/models.py:34-68`, `offering/agent_profiles/profile.py` (field list),
  `.kittify/charter/charter.md:178-220`, `docs/plans/doctrine/foundational-values-and-creed.md` (§2, §5, §7.6 to §8).
- **quickstart:** `doctrine/DOCTRINE_STACK.md:119-150, 205-214`, `doctrine/tactics/ammerse-analysis.tactic.md:1-30`.
- **wayfinder:** grep only; no creed, ethos or values content found (see §7).

## 2. Findings, ordered by architectural significance

### F1. The stated design rule is "values inform, they never decide"

- [DECISION] ADR-0028 (Accepted 2026-10-26), alternatives considered, "Derive tension from the two rules' value
  impacts": "Not chosen: values make trade-offs visible but never decide them, and two rules can conflict for
  reasons no value captures." (`charter docs/adr/0028...md:125-128`). Decision 2: tension "is authored, never
  derived from the value impacts of either rule" (`:77-78`).
- [INTENT] Conceptual model (doc_status active; rulings from concept sessions of 2026-10-26): "**Never
  auto-decide.** Values make trade-offs visible; the agent surfaces them instead of resolving them silently."
  (`charter docs/context/conceptual-model.md:352-353`). Guiding principle: "Adoption without losing autonomy ...
  It never takes away a person's own choices and preferences." (`:58-59`).
- [INTENT] Glossary, "Value (charter)", status canonical: "Values make trade-offs visible; the agent surfaces them
  and never decides them silently. The numeric layer (interaction matrix, ranking) is not part of the model yet."
  (`charter docs/glossary/charter/README.md:1024-1030`).
- [INTENT] (historical, core; doc_status draft, "design proposal. No build decision has been taken") the origin of
  the rule: "It must never auto-decide. It makes the trade explicit and the deviation visible, and demands a
  rationale. Numbers are conversation prompts, not verdicts." (`core docs/plans/doctrine/foundational-values-and-creed.md:88-90`).

### F2. The values layer (value set, value impact, creed, ethos) exists as concept and decision only; nothing represents it

| Concept | Decision / intent | Pack schema | HTTP contract | Charter service | open-packs content | Core Python |
|---|---|---|---|---|---|---|
| Value set (AMMERSE default, packs extend "half-open") | ADR-0014 context; conceptual model `:340-342` | none | none | none | none (AMMERSE appears only as a tactic and a template) | none |
| Value impact (`impacts` list `{value, strength, rationale}` on an artifact) | ADR-0028 decision 1 | none: no schema has an `impacts` property | none | none | none | none |
| Project creed (prose + value weights with rationales) | ADR-0014 D-3, D-4, D-5, decision 7; conceptual model `:347-349` | `charter.schema.json` has no creed property (`additionalProperties: false`) | none | none | none | none (`.kittify/charter/charter.md` is free prose) |
| Profile ethos (prose self-story) | conceptual model `:327-329`; glossary governance `:82-84` | `agent-profile.schema.json` has no `ethos` property and is closed | none | none | none | no `ethos` field on `AgentProfile` |
| Opening statement (computed from purpose, specialization, context, ethos) | "Operator ruling (concept session 2026-10-26), not yet ADR-backed" (`charter docs/architecture/logical-model.md:590-591`) | n/a | none found | none found | n/a | profile has a stored `initialization-declaration` instead |

- [CONTRACT] Property lists were read with a script over `charter contracts/packs/schemas/*.schema.json`:
  agent-profile, paradigm, directive, tactic and charter schemas carry no `impacts`, `ethos`, `creed`, `values` or
  `weight` property, and each is `additionalProperties: false`.
- [IMPL] (Charter service) `grep -rnE "ethos|creed|AMMERSE" service --include=*.java` (non-test) returns nothing.
  `impacts` appears in Java only as a retired relation name.
- [CONSUMER] (core) `grep -rniE "creed|ethos|value_impact|ammerse" src/charter src/specify_cli --include=*.py`
  returns only a mission-slug mention and migration snapshots naming the `ammerse-impact-analysis` tactic.
- [INTENT] The logical model says so itself: value impact's "field shape in the descriptor schemas and the
  contract" is "Candidate, undecided", and "Values, project creed and profile ethos are concepts now; their
  representation follows the creed contract set (#16, #77) and stays gated by experiment #2538 for the numeric
  layer." (`charter docs/architecture/logical-model.md:691-695`).
- [DECISION] ADR-0014 decision 7 (Accepted 2026-10-27, superseded in part by ADR-0028): "Creed data reaches the API
  after the cutover ... as a new contract set of additional operations ... Nothing creed-related gates the
  cutover." (`charter docs/adr/0014...md:94-99`).
- [INFERENCE] Every question in this brief about how values are "distributed and contextualised" therefore has an
  answer only at the level of intent. There is no file format, endpoint, example or fixture to probe.

### F3. Whether the creed and profile bias are numeric is decided twice, in ways that do not read alike

- [DECISION] ADR-0014 D-3: "The creed feeds arithmetic. Until something produces deltas for shipped artifacts, the
  arithmetic is research-grade: I8 and the ranking (I10) run on the corpus and fixtures only, and production reads
  the creed as prose with its rationales." D-4: the interview is "a plain budget form ... 100 points to distribute,
  a rationale per value". D-1: "`agent_profile` and `paradigm` carry a bias, as does the charter creed ... Its
  numeric bias list (about 126 cells for 18 profiles and 7 values) is held until the I8 probe returns go."
  Revisit trigger: "I8 returns go: ship the bias list and choose a production delta producer. I8 returns stop: drop
  the numbers and keep the prose layer." (`charter docs/adr/0014...md:70-89, 143-144`).
- [INTENT] Conceptual model, one week later (2026-10-26): a profile's ethos "is not a list of weights"
  (`:327-328`); the creed is "prose that tells agents the intent, plus value weights with rationales for
  heuristics" (`:347-348`); "The numeric layer (interaction matrix, ripple arithmetic, ranking) stays gated by
  experiment #2538" (`:336-337`).
- [UNCERTAIN] ADR-0014 D-1 foresees a numeric bias on agent profiles (and on paradigms); the conceptual model says
  the ethos is not weights and gives paradigms principles, not a bias. ADR-0028 supersedes ADR-0014 only on D-2.
  Whether "bias" (ADR-0014) and "ethos" (conceptual model) are the same concept, and whether the profile and
  paradigm bias is still intended, is not stated anywhere I read. Both documents are in force.
- [UNCERTAIN] The gate is named "I8 probe, issue #21" in ADR-0014 and "experiment #2538" in the conceptual and
  logical models. I could not confirm these are the same experiment (issue trackers were not read).
- [INFERENCE] The numeric layer is therefore a live, conditional possibility, not a rejected one. The "never
  auto-decide" rule is the stated constraint on it, but no accepted record states what a ranking (I10) may do with
  its result once a delta producer exists.

### F4. Tension is the one value-adjacent mechanism that is built end to end, and it is built to inform

- [DECISION] ADR-0045 (Accepted 2026-11-18, rulings G1 to G3 on 2026-11-19), decision 1: `tension` is a
  bidirectional relation, guidance to guidance, that "carries `when` and `rationale` and no strength"
  (`charter docs/adr/0045...md:74-77`). The `impacts` relation and its edge strength are "retired outright"
  (ADR-0077 decision 6, Accepted 2026-11-13; cited at `0028:79` and `0045:257-258`).
- [DECISION] ADR-0045 decision 10: "The governance walk does not follow `tension` (it is not a reach relation): a
  tension never brings an artifact into a context, a governance read or a cascade." Decision 13 repeats it for the
  activation cascade and closure reach (`:199-200, :234`).
- [DECISION] ADR-0045 decision 11: a finding is "a tension in force that nothing in force reconciles"; "**It
  warns.** A finding never refuses a write or a read, and no activation write carries it as a warning."
  (`:210-213`).
- [DECISION] ADR-0045 decision 12: the resolution vocabulary is closed, `[reconcile, deactivate_one_side]`.
  `reconcile` "is always listed and has no link" (it is pack work). `deactivate_one_side` is offered with exclude
  links "except a side that is locked or required, whose exclusion is refused" (`:217-225`).
- [CONTRACT] `charter contracts/charter/schemas/TensionFinding.yaml` (code enum `unreconciled_tension`, resolutions
  enum, "A finding never refuses"); `ContextTension.yaml` (`source, target, when?, reason?, reconciledBy`);
  `EffectiveActionContext.yaml` lists `tensions` as a required member; `contracts/charter/scenarios/tensions.feature`
  cases 1 to 3 pin a reconciled tension, an unreconciled one with a finding and both resolutions, and a tension
  with one side out of force.
- [IMPL] (Charter service) `service/packs/.../application/TensionsInForce.java:24-36` implements "in force when
  both resolved sides are", canonical order, first-writer keeps `when` and `reason`, and "a link to one side only
  reconciles nothing". Not executed here; read only.
- [CONSUMER] (packs) Real content exists: 6 `tension` edges and 6 `reconciles_tension` edges, all in
  `packs/foundation` (`directive.graph.yaml:135-138, 165-168, 532-560`; `procedure.graph.yaml:129-140, 166-181`).
  Each tension edge carries a prose `reason`. `DIRECTIVE_024` is in tension with `DIRECTIVE_025` while
  `DIRECTIVE_025` requires `DIRECTIVE_024`, the case ADR-0028 decision 3 was written for.
- [INFERENCE] The service's role on a tension is entirely descriptive: it reports the pair, the authored words,
  the reconcilers in force, and the two ways out. It selects nothing and ranks nothing.

### F5. Obligations and value-based preferences are different mechanisms, and no mechanism lets a value displace an obligation

| | Mandatory obligation | Value-based preference |
|---|---|---|
| Mechanisms | required floor (must-have items of a governing preset, ADR-0031); `locked` artifacts; guards (ADR-0054); directive `enforcement: required` | value impact, creed, ethos (concept only); tension and reconciler (built); paradigm principles (built) |
| Effect | refuses a write (`409 artifact_required`, `artifact_locked`), keeps an artifact in force, blocks a transition | text and findings shown to a participant |
| Can be overridden by a value? | no path found | n/a |

- [DECISION] ADR-0020 and ADR-0059 (both Accepted): "an artifact is in force when selected, required or locked,
  and not denied"; a deactivation of a required or locked artifact is refused `409` (`charter docs/adr/0020...md:367,
  :407`; `0059:198-201`). ADR-0054 (Accepted): a guard is an enforced check that fails closed
  (`charter docs/glossary/charter/README.md:356-358`).
- [DECISION] The one place the two meet is ADR-0045 decision 12: a tension finding does not offer
  `deactivate_one_side` for a locked or required side. [INFERENCE] So when a tension touches an obligation, the
  obligation stands and only `reconcile` (or excluding the other side) remains.
- [INFERENCE] No document I read states the rule "a value may never displace an obligation" in those words. It
  follows from structure: values have no representation (F2), tension has no reach and never refuses (F4), and the
  floor is judged without reading either. Whether the rule is intended as a principle is a question for the
  Architect (§6).
- [CONTRACT] Directive `enforcement` has three levels, `required`, `lenient-adherence`, `advisory`
  (`charter contracts/packs/schemas/directive.schema.json`, `$defs.Enforcement`). This is a second, per-rule
  obligation scale, distinct from the activation-level "required" of the floor. [UNCERTAIN] The two uses of the
  word "required" are not reconciled in any document I read.
- [IMPL] (Charter service) the service carries `enforcement` through reads and writes and applies one rule to it:
  "A lenient-adherence directive needs at least one explicit allowance." (`charter service/packs/.../domain/
  Directive.java:36-39`). It does not otherwise act on the level.
- [CONSUMER] (core) Core adds an **enforcement lattice** over reconcilers: for every active directive-to-directive
  `reconciles_tension` edge, the reconciler's rank must be at least the operand's, and "reconciler ... must never
  be promoted to 'required'" (`core src/charter/activation/consistency_check.py:1413-1427, 1478-1486`; ranks at
  `offering/directives/models.py:34-38`). A lattice violation makes the charter incoherent; an unreconciled
  tension does not ("a tension is a competing-doctrine signal for the operator to weigh, not a config<->doctrine
  defect", `:244-251`).
- [IMPL] (Charter service) No lattice check exists: `grep -rniE "lattice" service docs` in charter returns
  nothing. [INFERENCE] The rule "a reconciler is guidance for weighing, never itself a hard obligation" is
  enforced only in the Python charter and is absent from the Charter design documents.
- [CONSUMER] (packs) Distribution of the 62 directives with an `enforcement:` line: 49 `required`, 10
  `lenient-adherence`, 3 `advisory`. Both tension operands (`DIRECTIVE_024`, `DIRECTIVE_025`) and their reconciler
  are `lenient-adherence`.

### F6. A reconciler is where a trade-off is settled, and it settles it in prose addressed to the participant

- [CONSUMER] (packs) `RECONCILE_CHANGE_SCOPE_TENSIONS` states that the tension between its three operands "is real
  and intentionally left unresolved at the rule level", that it "does not retire, weaken, or supersede" any of
  them, and that "all three remain independently valid, co-activatable rules"
  (`packs packs/foundation/directives/reconcile-change-scope-tensions.directive.yaml:5, :12`).
- [CONSUMER] (packs) Its procedure gives a **fixed default order** (smallest viable diff picks the file set; the
  Boy Scout Rule governs cleanup inside it; Locality of Change brakes growth) and ends: "Record what was folded in,
  what was deferred and why in the task or review context. Never pick a side silently."
  (`packs packs/foundation/procedures/change-scope-tension-resolution.procedure.yaml:14-28`).
- [INFERENCE] This is the model's worked example of preserving a trade-off: both rules stay in force; a third
  artifact gives an ordered heuristic and a duty to record the outcome; the ordering is an ordinal priority among
  three named rules for one named situation, written in prose, with no number. It does decide a default, but the
  decision is made by a pack author in text, applied by the participant, and is itself only `lenient-adherence`.
- [CONSUMER] (core) Core's own project charter restates the same reconciliation in prose
  (`core .kittify/charter/charter.md:181-218`). [INFERENCE] This prose section is the nearest thing to a creed in
  use that I found: it is the project's own voice on how it weighs competing rules. It is not labelled a creed and
  carries no value weights.

### F7. Paradigms act at selection through the graph, and at judgement through ordered, unweighted principles

- [INTENT] A paradigm "has no rules of its own. It explains why a set of guidance belongs together." It is
  "adopted"; "Adopting it brings in the guidance it points at". "A paradigm is not an exclusion rule. Trade-offs
  between paradigms are expressed through values and tension." (`charter docs/context/conceptual-model.md:176-187`).
- [DECISION] ADR-0067 (Accepted 2026-11-10): a principle is a closed `{name, description}`; "Order is significant
  ... the author ranks the ideas"; no count cap, "review, not a number, keeps the list short"
  (`charter docs/adr/0067...md`, decisions 1, 3, 4).
- [CONTRACT] A principle carrying a `weight` member is refused: `[{"name": "Fast", "description": "Quick.",
  "weight": 1}]` gives `422 validation_failed` and nothing is written
  (`charter contracts/charter/scenarios/paradigms.feature:131-148`). [INFERENCE] The refusal follows from the
  closed schema, not from a rule aimed at weights, but it is a contract-level guarantee that principles stay
  unweighted.
- [CONSUMER] (packs) 12 paradigm files exist; `trunk-based` states five principles and has `requires` edges to
  three directives (`packs packs/foundation/paradigm.graph.yaml`). So adopting a paradigm decides what else is in
  force (selection), by ordinary `requires` cascade.
- [CONSUMER] (core) The Python charter uses paradigms as seeds of the action walk but does not deliver them as
  text: the bundle comment speaks of "never-delivered kinds like `paradigm`"
  (`core src/charter/activation/action_governance_bundle.py:140-142, 190-194`).
- [CONTRACT] The service's action context does list a paradigm the mission type scopes
  (`charter contracts/charter/schemas/EffectiveActionContext.yaml`, description, ownership rule). [UNCERTAIN]
  Whether a paradigm's principles reach an agent's prompt in any client is not verified.
- [UNCERTAIN] Conceptual model open questions: which shipped paradigms fail the paradigm test, and whether a
  paradigm that points at no guidance is valid (`:413-416`). The paradigm test's glossary status is `proposed`.

### F8. Where numbers and weights do exist in the ecosystem

| Where | What | Decides or informs | Evidence |
|---|---|---|---|
| Routing catalog (model recommendation) | weights 0 to 1 over fit, cost, risk, latency; a weighted sum | informs: "The recommendation is advisory only. There is no enforcement mode"; "Ties are not broken: every tied model is answered" | [DECISION] ADR-0080 decisions 4, 10, 11 (`charter docs/adr/0080...`); [CONTRACT] `RoutingCatalogWeights.yaml` |
| Profile selection, Charter model | ordered rules (role fit, then specialization, then fallback); "no hidden tie-break", the client picks among ties | decides the candidate set, not the winner of a tie | [DECISION] ADR-0032 decision 8 (Accepted, amended); conceptual model `:262-286` |
| Profile selection, core today | "a weighted score: role is a 10% signal ... ties yield one winner" | decides | [INTENT] conceptual model appendix A `:441-443`, reporting core; not re-verified in core code |
| Profile `routing-priority` (10 to 100) | declared ranking among equally fitting profiles ("specificity level") | decides order among candidates | [CONTRACT] `agent-profile.schema.json`; conceptual model `:271-274` |
| Directive `enforcement` | three-level ordinal | marks obligation strength; core ranks it for the lattice | F5 |
| AMMERSE impact analysis tactic | participant assigns −1 to +1 per value, with first- and second-order formulas | informs: "Treat numeric outputs as conversation prompts, not deterministic verdicts" | [CONSUMER] `packs packs/architecture/tactics/analysis/ammerse-impact-analysis.tactic.yaml:10-33` |
| Creed weights, value impact strength, profile bias | 100-point budget; signed strength; bias cells | not built; research-grade by ADR-0014 D-3 | F2, F3 |

- [INFERENCE] No value weight, score or priority participates in any resolution the Charter service performs
  today. The only arithmetic in the service is the model recommendation, which is advisory and concerns cost and
  fit of language models, not governance values.
- [INFERENCE] The AMMERSE tactic is the only place a participant is asked to do value arithmetic today. It is a
  technique a participant chooses to run, in the `architecture` pack, unconnected to any value-set artifact.

### F9. Central table: does each mechanism inform judgement or make a decision?

"Stage" is one of: selection (what gets activated), resolution (what wins), execution (what a step does),
judgement (text shown to a human or agent).

| Mechanism | Intended role | Contract | Charter service | Consumer (core / packs) | Stage | Informs or decides |
|---|---|---|---|---|---|---|
| Value set | named qualities a rule costs or gains on | none | none | none | judgement (intended) | informs (intent only) |
| Value impact (`impacts` list) | per-value strength with required rationale; "rationale wins" | none ("candidate, undecided") | none | none | judgement (intended) | informs (intent only) |
| Project creed | project's voice: prose plus value weights for heuristics | none; planned as a later additive contract set | none | core charter.md prose only | judgement; arithmetic research-grade | informs today; numeric use undecided (F3) |
| Profile ethos | prose self-story an agent embodies | none | none | no field; `purpose`, `specialization`, `initialization-declaration` exist | judgement | informs |
| Paradigm (adoption) | brings in the guidance it points at | `paradigm` kind; relationships in graph documents | cascade over `requires` | 12 paradigms in packs; core seeds the walk from them | selection | decides (what is in force) |
| Paradigm principles | ordered core ideas | `Principle {name, description}`, closed | stored, answered in authored order | authored in packs; not delivered as text by core | judgement | informs |
| `tension` relation | marks two valid rules that pull apart | `Relation` enum, `EffectiveGraphEdge`, `ContextTension` | `TensionsInForce` | 6 edges in packs; core reads `in_tension_with` | judgement | informs |
| Unreconciled-tension finding | warns of a co-activated pair nothing reconciles | `TensionFinding`, `getActivationTensions` | built; never refuses | core: `charter activate` warning and consistency-check JSON, not folded into `coherent` | judgement (operator) | informs |
| `reconciles_tension` / reconciler | names the artifact that tells how to weigh the pair | relation; `reconciledBy` | computed per tension | packs: one directive and one procedure | judgement | informs through the service; the reconciler's own text sets a default order (F6) |
| Core enforcement lattice | keeps a reconciler from being weaker than its operands, or `required` | none | none | core consistency check; folded into `coherent` | authoring gate | decides (refuses an incoherent charter), core only |
| Directive `enforcement` | strength of one rule | enum of three | carried; one allowance rule | core ranks it | judgement, and core's lattice | mostly informs; no runtime enforcement found |
| Required floor / `locked` | what must be in force | `409 artifact_required`, `artifact_locked` | built | preset must-have items, `policy.yaml` | selection and resolution | decides |
| Guard | enforced check before a transition | `guard.schema.json`, guard/1 interface | declares; the client runs it | core runs it | execution | decides (fails closed) |
| Profile selection | fills a role | reads under an activation | ordered rules; ties returned | core: weighted score, one winner | resolution | decides the candidates; a tie goes to the client |
| Model recommendation | suggests a model | `ModelRecommendation` | weighted sum, advisory | not verified | judgement | informs |

### F10. How a tension reaches a participant today

- [CONTRACT] Three service reads carry it: the effective graph (a `tension` edge with `when`, `reason`,
  `reconciledBy`), the effective action context (`tensions`, only pairs whose two sides the context lists in
  force), and `GET /activations/{id}/tensions` (all tensions plus findings with links)
  (ADR-0045 decisions 9 to 11; `tensions.feature`).
- [CONSUMER] (core) At activation time the CLI prints, per unreconciled pair: "`<a>` is in tension with `<b>`.
  Resolve by: (1) deactivating one side, or (2) activating a reconciler that bridges both."
  (`core src/specify_cli/cli/commands/charter/activate.py:660-667`). This surface is best-effort: a graph load
  failure returns no warnings (`:656-659`).
- [CONSUMER] (core) Per action, the governance bundle carries `tension_arbiters` and `unarbitrated_tensions`
  (`core src/charter/activation/action_governance_bundle.py:147-157`). `grep -rnE "tension_arbiters|
  unarbitrated_tensions" src --include=*.py` finds only where they are defined and copied; I found no renderer in
  `src` that turns them into prompt text. [UNCERTAIN] So whether an agent executing a step in core is ever shown
  that two of its delivered rules are in tension, other than by reading the reconciler artifact when it is
  delivered, is not established.
- [INFERENCE] In practice the participant-facing statement of a trade-off today is the reconciler artifact's own
  text (F6) and the project charter's prose, both delivered as ordinary guidance.

## 3. Discrepancies

| # | Between | Discrepancy | Evidence |
|---|---|---|---|
| D1 | intended semantics vs contracts, service, consumers | Values, value impact, creed and ethos are "part of the model now" and glossary-canonical, with no representation anywhere. The glossary says the creed is "Stored through the register API"; no such field or operation exists. | F2; `charter docs/glossary/governance/README.md:72-74` |
| D2 | two accepted or active Charter documents | ADR-0014 D-1 and D-3 (numeric bias on profiles and paradigms; "the creed feeds arithmetic") against the conceptual model (ethos "is not a list of weights"; never auto-decide). | F3 |
| D3 | Charter service vs core (consumer) | Spelling: the service and open-packs HEAD spell the relation `tension` and refuse `in_tension_with` as unknown (ADR-0045 decision 2). Core's `Relation` enum has `in_tension_with` and no `tension` (`core src/charter/offering/drg/models.py:146`). Core's pinned open-packs commit `a79c3631` still spells it `in_tension_with` (2 edges in `packs/built-in`); open-packs HEAD has 6 `tension` edges. | probe below |
| D4 | core vs core, and core vs service | "Reconciled" has three definitions. Service and core's action walk: one artifact must reach **both** sides (`query.py:168-171`, intersection). Core's consistency check and activate warning: each side reached by **any** active reconciler, possibly different ones (`consistency_check.py:1321-1332, 1366`, "General rule"). | read, not executed |
| D5 | core vs Charter design | Core's enforcement lattice (reconciler never `required`, never weaker than its operand) has no counterpart in the Charter ADRs, contract or service. | F5 |
| D6 | core vs service | Resolution vocabulary: core has two fixed strings always shown; the service has a closed enum where `deactivate_one_side` is conditional on the floor and locks. ADR-0045 decision 12 records this as a known divergence ("Core's two fixed strings are evidence, not the specification"). | `0045:226` |
| D7 | core project charter vs pack content | Core's charter.md calls `RECONCILE_CHANGE_SCOPE_TENSIONS` "directive, advisory" (`:198`); the pack file says `enforcement: lenient-adherence`. Core pins an older open-packs commit, so this may be drift over time; not checked at the pin. | F6 |
| D8 | Charter glossary vs Charter decisions | The glossary entries for `reconciles_tension` and `rejects` still name `src/charter/offering/drg/models.py` (core Python) as "Canonical source", although ADR-0015 makes the charter repository canonical. | `charter docs/glossary/charter/README.md:708-722` |
| D9 | historical vs intended | The quickstart doctrine stack put "Guidelines (values, preferences)" at the **highest precedence**: "Guidelines override all other layers" (`quickstart doctrine/DOCTRINE_STACK.md:124-138`). In the Charter model values never decide and obligations are a floor. The Charter glossary still carries a "Guideline" entry "at the highest precedence" with no status line (`charter docs/glossary/charter/README.md:366-368`). | read |
| D10 | Charter model vs core | Opening statement is "computed, not stored"; core profiles store an `initialization-declaration`. Paradigms are listed in the service's action context; core never delivers them as text. | F2, F7 |

Probe for D3 (reproducible):

```
cd spec-kitty-open-packs
git grep -hoE "relation: (tension|in_tension_with)$" a79c36318b7a506ca2ab26d74705c5e3e406004f -- packs/built-in | sort | uniq -c
git grep -hoE "relation: (tension|in_tension_with)$" HEAD -- packs | sort | uniq -c
```

Result here: `2 relation: in_tension_with` at the pin; `6 relation: tension` at HEAD.

## 4. Limitations and ambiguities

- [UNCERTAIN] "Half-open" extension of the value set by packs (conceptual model `:340-342`) is not defined
  anywhere I read: who may add a value, whether a project may drop one, and how a creed's weights relate to an
  extended set.
- [UNCERTAIN] "The rationale wins when they disagree" (ADR-0028 context) is a rule about how a participant reads
  an entry. Nothing says who detects a disagreement. Core's draft design proposes a sign-versus-rationale lint
  (`foundational-values-and-creed.md` §8); that document is a draft and is superseded on D-1 to D-5 by ADR-0014.
- [UNCERTAIN] ADR-0014 D-1 says `toolguide` carries no values because it is "consulted, not adopted". Which kinds
  may carry an `impacts` list after ADR-0028 ("An artifact may carry an `impacts` list") is not restated.
- [UNCERTAIN] Tension endpoints are "guidance to guidance". The packs hold tensions between procedures and between
  a directive and a tactic. Whether a tension between two **paradigms** is expressible as an edge, as the
  paradigm glossary entry implies ("Tensions between paradigms are expressed through values and the `tension`
  relationship"), depends on whether `paradigm` is in the `GUIDANCE` endpoint set; I did not read `EndpointTable`.
- [UNCERTAIN] ADR-0045 lists three "open review items" still marked in the accepted text (orientation on a
  registration write, the `relation` parameter on removal, tension words on tension edges only).
- A tension has no strength, no direction and no condition other than free-text `when`. [INFERENCE] The model
  therefore cannot say "A usually yields to B"; only a reconciler artifact can, in prose.
- A tension under an action context is listed only when both sides are in force in that context "(state active; a
  suggestion does not count)" (ADR-0045 decision 10). [INFERENCE] A tension between a delivered rule and a merely
  suggested one is not shown at the step.
- Service behaviour was read from source and feature files, not executed.

## 5. Evidence relevant to Wayfinder design sessions

- [INFERENCE] The ecosystem has one clean, built example of "inform, do not decide": tension, with authored prose
  reasons, reconcilers, a non-refusing finding, and a closed resolution vocabulary that respects the floor. It is
  the reference pattern for any further value-based guidance.
- [INFERENCE] The model separates four things that are easy to conflate: what is in force (selection: floor,
  locks, paradigm cascade), what a step must pass (execution: guards), how strongly one rule binds (directive
  enforcement), and how a participant weighs rules that are all in force (tension, reconciler, creed, ethos). Only
  the last is the home of values, and it is entirely text.
- [INFERENCE] The legitimate trade-off is preserved by keeping both rules in force and attaching a third artifact,
  not by a score. The only shipped reconciler settles its trade-off with an ordinal order of three named rules and
  a duty to record the outcome.
- [INFERENCE] The numeric layer (creed weights, value-impact strengths, bias, ranking) is decided as
  research-grade and gated on an experiment whose pass rule ADR-0014 says must be fixed before it runs. Any 5.0
  design that assumes either its presence or its absence is assuming an outcome that is not yet recorded.
- [INFERENCE] The historical stack ranked values above directives; the Charter model inverts that. Readers who
  know the older "doctrine stack" may carry the old precedence into the new vocabulary.
- wayfinder@0c1b32965 holds no content on creeds, values, ethos or tension as Charter concepts (grep hits are
  unrelated uses of the word "tension" in quality-attribute pages).

## 6. Questions requiring Architect judgement

1. Is "a value-based preference never displaces a mandatory obligation" an intended principle of the model, or
   only a consequence of what is built so far?
2. ADR-0014 D-1 gives agent profiles and paradigms a (possibly numeric) bias; the conceptual model says ethos is
   not weights and gives paradigms principles. Which reading holds, and is "bias" the same concept as "ethos"?
3. If the experiment returns "go", what may a ranking do: order text shown to a participant, or affect selection
   or resolution? "Never auto-decide" constrains this but no record draws the line.
4. Is the creed one artifact with two parts (prose and weights), and does the prose part ship independently of the
   gate? ADR-0014 D-3 says production "reads the creed as prose"; no representation is decided.
5. Is core's enforcement lattice (a reconciler is never `required` and never weaker than its operands) part of the
   intended Charter semantics, or a core-only rule to be dropped?
6. What does directive `enforcement` mean operationally, next to the activation-level "required" floor? Is
   `advisory` a value-like preference or a weak obligation?
7. Must a single reconciler reach both sides of a tension (service, core action walk), or may two reconcilers
   cover one side each (core consistency check)?
8. Is a reconciler allowed to state a fixed resolution order, as the shipped one does, or should it only frame the
   weighing? The shipped example does the former while saying the tension is "intentionally left unresolved at the
   rule level".
9. Should a participant executing a step be told that two delivered rules are in tension, or is delivering the
   reconciler enough? The service contract carries it; core carries it but does not appear to render it.
10. Is the glossary's "Guideline" (highest precedence) still a concept of the Charter model?

## 7. Not verified / could not inspect

- The Java service was not run; all service behaviour is from source, schemas and feature files.
- GitHub issues and epics (#16, #21, #77, #602, #2538) were not read; their content is known only as cited in the
  documents.
- `EndpointTable` (which kinds are "guidance") and the full `Relation.yaml` text were not read.
- Core's profile-selection weighted score was taken from the conceptual model's appendix, not re-read in code.
- Core's prompt renderers were checked by grep for tension fields only; I did not trace every rendering path, and
  did not run `spec-kitty charter context`.
- Core tests, the pack composer and spec-kitty-events were not inspected for this topic.
- ADRs 0032, 0053, 0059 were read by grep only; I found nothing in them on values or creeds beyond what is cited.
- Core's fetched pack tree at its pin was inspected only for the tension spelling (D3), not for directive
  enforcement values (D7).
