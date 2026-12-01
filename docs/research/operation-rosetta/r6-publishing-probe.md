---
title: "R6: Non-software expressiveness probe (publishing organisation)"
description: Historical research report on an experiment that wrote a publishing organisation as a Charter Pack and exercised it with the existing tooling, with its limits.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 7
  label: "R6 Meridian Press probe"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R6 of Operation Rosetta. Its bottom line as first written is stronger than the evidence; the note under it and the synthesis give the narrower form.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R6: Non-software expressiveness probe (publishing organisation)

Researcher R6, Operation Rosetta. Date of the runs: 2026-11-30.

## 0. Bottom line

> **Coordinator's note, added after independent verification.** The bottom line below says the Mission
> "reached `done` with its mandatory libel gate answered skipped". Read that narrowly. The gate was a
> free-text required input (`requires_inputs`) on a step written for the probe in a project-layer mission
> definition; it is not a guard and not an obligation declared through Charter, and nothing links it to the
> required directive. It did block until a value was given. `done` is the runtime's end-of-steps state:
> work packages, review, accept and consolidate were not exercised. The outputs for the deactivation
> refusal, the same-id override and `charter org remove` are quoted in this report but were not captured to
> disk. The override was a field-level merge (5 fields replaced, 6 inherited), not a whole replacement. The
> synthesis (`00-synthesis.md`) states these results in the narrower form.

A fictional publishing house ("Meridian Press") can be written as a Charter Pack, registered, activated and
run as a Mission with the installed CLI. Two Missions were created; one ("Glass Harbour", a memoir) was
advanced to `done`.

It reached `done` with its mandatory libel gate answered "skipped, schedule is tight", with no libel report
on disk, and with seven-line step prompts that carried none of the pack's guidance. So the organisation is
**expressible as content and as a step sequence**, and the required floor **resists deactivation**, but the
obligations, the tension, the lexicons and the creed are **not operative at the point of work**.

Second headline: the pack the CLI runs and the pack the Charter service's published contract accepts are
**two different packs**. Of the 56 files of the CLI-shaped pack, the service contract accepts 8, finds 12
invalid and refuses 33 by name as retired. The service-shaped rewrite validates against all service
schemas and is refused by the CLI with 8 errors.

## 1. Scope and what was actually exercised

**Implementation exercised.** The installed `spec-kitty` 4.0.0rc9 is an editable install of
`/home/user/spec-kitty` at `f6b0050689`. That is **not** the pinned `spec-kitty@5b8f2318c` (the pinned
commit is not an ancestor; 85 files differ). Line references below were re-checked in the pinned worktree
and hold there. The CLI runs Core's **Python** charter (`src/charter`). The **Java Charter service was not
run** (`spec-kitty service status`: "No service is pinned in this spec-kitty version yet"). Everything
said about the service rests on its published schemas and ADRs, validated standalone with `jsonschema`.

**Read.** spec-kitty-charter@acb4b140b: `contracts/packs/README.md`, `contracts/packs/file-kinds.yaml`,
`contracts/packs/schemas/*.schema.json` (mission-type, lifecycle, guard, glossary, org-fragment, preset,
policy, pack-descriptor, agent-profile, directive, procedure, styleguide, charter),
`contracts/charter/schemas/ContextTension.yaml`, `EffectiveActionContext.yaml`, ADR-0014, ADR-0045 and
ADR-0050 (decision sections), status lines of ADR-0012/0028/0030/0031/0044/0049/0054,
`docs/glossary/governance/README.md` (Creed, Ethos). spec-kitty-open-packs@f608be11b: `packs/internal`,
`packs/qa` (mission type), `packs/foundation` (lifecycle, guards, tension edges). Core:
`src/charter/activation/{context,org_charter,pack_manager}.py`,
`src/charter/offering/drg/{models,org_pack_loader}.py`,
`src/charter/offering/missions/{models,mission_type_repository,mission_step_repository}.py`,
`src/specify_cli/mission_loader/contract_synthesis.py`, `src/runtime/next/runtime_bridge_cores.py`,
`docs/api/missions.md`.

**Built** (all under `rosetta/probe/publishing/`, nothing written to `rosetta/src`):

| Path | What |
|---|---|
| `build_orgpack.py` → `meridian-press/` | The org pack in the shapes the CLI accepts (56 files) |
| `build_servicepack.py` → `meridian-press-svc/` | The same organisation in the service's published shapes (36 files) |
| `validate_service_schemas.py` | Standalone classifier + `jsonschema` validator over `contracts/packs` |
| `proj/` | Scratch git repo, `spec-kitty init --ai claude`, 61 commits, three Missions |
| `svc-validate-*.txt`, `cli-validate-svcpack.txt`, `ctx-*.{txt,json}`, `prompt-*.md`, `logs/` | Captured outputs |

Reproduce the pack: `python3 build_orgpack.py meridian-press && spec-kitty charter org validate meridian-press`.

Pack content: 6 directives (2 required, 3 forming a tension triangle, 1 optional), 2 tactics, 3 procedures,
1 styleguide, 5 agent profiles (acquisitions editor, copy editor, legal reviewer, production manager,
marketing lead), 2 glossary packs, 3 templates, 2 mission types, 1 preset, a DRG fragment with 13 edges.
Project layer: a creed directive, a custom mission definition, two action indexes, two step contracts.

## 2. Results per requested item

Columns: (a) validates against schema, (b) loads/activates in the CLI, (c) reaches a participant in
context, (d) operationally enforced or executed. For (a), "CLI" means the Python validator and "svc" means
the service's JSON Schemas. Each cell is yes / no / partial / not tested.

| # | Item | (a) schema | (b) CLI loads | (c) reaches participant | (d) enforced / executed |
|---|---|---|---|---|---|
| 1 | Shared governance, editorial practices | CLI yes. svc: directives and tactics yes as written; procedures and styleguide only after reshaping | yes | partial: full text only for the four software action names; ids only for `copyedit`, `legal-read` | no (guidance only) |
| 2 | Specialist profiles, differing ethos | CLI yes. svc only with `role` instead of `roles`; `ethos` refused | yes | partial: by explicit `--include agent-profile:<id>`; not in the step prompt | partial: profile recorded on the Op; no check that the role acted |
| 3 | Templates | no schema exists (payload) | yes | partial: `spec.md` is scaffolded from the assessment template; the rights form is listed but cannot be fetched | partial: scaffold executed; completion not checked |
| 4 | Optional vs required guidance | yes (both) | yes | partial: shown in bootstrap text only | yes for deactivation |
| 5 | Integrity restriction | svc `policy.yaml` yes; CLI refuses the key | partial | not tested | partial: deactivation refused; shadowing and pack removal allowed |
| 6 | Two mission types, own lifecycles | step sequences yes (both). States, transitions, guards: svc lifecycle and guard kinds yes, but not attachable to a mission type; CLI has neither kind | yes | partial: step id and title only | partial: sequence and input gates executed; evidence and guards not |
| 7 | Editorial and legal lexicons | yes (both, different shapes) | yes | no, unless fetched by id | not tested |
| 8 | Project creed (competing values) | no place in either contract; as a directive: yes | as a directive: yes | partial: text for software action names; id only for publishing actions | no |
| 9 | Mandatory obligation (libel review) | yes | yes | partial (as item 1) | **no**: Mission completed with the gate answered "skipped" |
| 10 | Practices in tension | yes (both; token differs) | yes | partial: in `--json` only, one side only, software action names only | partial: advisory warning; never blocks |

## 3. Findings, by architectural significance

### F1. A mandatory obligation is protected against deactivation but not against being ignored [IMPL, Python charter + runtime]

Deactivation of every required kind was refused:

```
$ spec-kitty charter deactivate directive LIBEL_REVIEW_BEFORE_PUBLICATION
Error (DEACTIVATION_REFUSED_REQUIRED): Cannot deactivate directive 'libel-review-before-publication':
required by org pack 'meridian-press' (required_directives). Nothing was recorded.   [exit 1]
```

The same refusal came for `procedure libel-read`, `agent-profile legal-reviewer-lena` and
`glossary-pack legal-lexicon`.

Execution is another matter. The mission definition has a gate step `libel-clearance` with
`requires_inputs: [libel_clearance_ref]`. The gate does block until something is answered (two more
`--result success` calls and one `--result failed` all returned `decision_required`). Then:

```
$ spec-kitty next --agent claude --mission glass-harbour-01M8PAST --result success \
    --answer "skipped, schedule is tight (answered by the marketing agent)"
{'kind': 'step', 'mission_state': 'libel-clearance', 'answered': 'input:libel_clearance_ref', ...}
... produce → publish → retrospective →
{'kind': 'terminal', 'mission_state': 'done', 'reason': 'All mission steps completed'}
```

No `libel-read-report.md` existed (the `legal-read` step declares `expected_output: libel-read-report.md`).
The answer is free text, nobody checks who gave it, and the event log records it with
`"actor_id":"claude","actor_type":"human"`. `enforcement: required` on the directive changed nothing in
this run. The `assess` step likewise advanced with an unedited template as `spec.md`.

[INFERENCE] In the Python implementation "required" means "cannot be switched off in the activation
ledger". It does not mean "must be discharged before the work proceeds".

### F2. The pack that runs and the pack the contract accepts are disjoint [CONTRACT vs CONSUMER]

`validate_service_schemas.py` applies `contracts/packs/file-kinds.yaml` and the JSON Schemas.

| Pack | Service contract verdict | CLI verdict |
|---|---|---|
| `meridian-press` (CLI shape, 56 files) | 8 valid, 12 invalid, 33 retired, 3 payload | `Pack validation: 0 errors, 0 advisories`; runs |
| `meridian-press-svc` (service shape, 36 files) | 27 valid, 3 payload, 6 Markdown (structure not checked) | `Pack validation: 8 errors`, exit 1 |

Every file the CLI needs to make a mission type exist and run is in the service's `retired` table, which
the README says is "refused by name with its rule's reason, never skipped":
`mission_types/*.yaml`, `mission-steps/**`, `missions/*/mission-runtime.yaml`,
`mission_types/*/governance-profile.yaml`, `missions/*/actions/*/index.yaml`, `org-charter.yaml`,
`**/*.glossary-pack.yaml`, `**/*.step-contract.yaml` (`file-kinds.yaml` lines 315-358).

Field-level disagreements found on files both sides model:

| File | Service schema | CLI |
|---|---|---|
| agent profile | `role` required, `roles` refused | scaffolds `roles: [...]`; schema calls `role` "deprecated scalar form" |
| procedure | `title`, `description` | `name`, `purpose` |
| styleguide | `principles` are objects | `principles` are strings |
| preset | `id`, `schema_version`, items `{id, must_have}` | `name`, plain id lists, `mission_type_activations` |
| org fragment | only `nodes`, `edges`; relation `tension` | scaffolds `pack_name`, `source_kind`, `layer_index`...; accepts both `in_tension_with` and `tension` |
| pack.yaml | `mutability_policy` allowed; ULID pattern enforced | `mutability_policy`: "Extra inputs are not permitted"; a malformed ULID passed |

On the last row: my first `pack_id` contained `L` and `I`, which are not Crockford base32. The CLI accepted
it; the service schema rejected it. That was my authoring error, and it shows the CLI does not check it.

[DECISION] This direction is deliberate on the service side (ADR-0044, ADR-0049, ADR-0031 as amended, all
Accepted). [UNCERTAIN] Which shape a pack author should write today is not answerable from the two
together: `spec-kitty charter org init` scaffolds `org-charter.yaml`, which the service retires.

### F3. Rich context is keyed to four software action names [IMPL, Python charter]

`src/charter/activation/context.py:119`:
`BOOTSTRAP_ACTIONS = frozenset({"specify", "plan", "implement", "review"})`. At line 328 any other action
gets the compact render unless an action node for it is declared in the graph.

```
$ spec-kitty charter context --action copyedit --mission-type book-publication
Governance:
  - Template set: software-dev-default
  - Paradigms: atomic-design, behaviour-driven-development, ... git-flow, ... trunk-based
Directive IDs:
  - EMBARGO_DISCIPLINE ... RIGHTS_CLEARANCE_REQUIRED      (ids only, 28 lines in all)
```

The same project with `--action implement` returns 802 lines with the full directive texts, creed
included. An org pack cannot declare the action node that would lift the restriction:

```
nodes.22.kind  Value error, unknown kind 'actions': not in the canonical org-pack kind universe ...
['agent_profiles', 'assets', 'directives', 'glossary_packs', 'mission_step_contracts', 'mission_steps',
 'mission_type', 'mission_types', 'paradigms', 'procedures', 'skills', 'styleguides', 'tactics',
 'templates', 'toolguides']
```

[CONTRACT] The service's `org-fragment.schema.json` does list `actions` as a node kind. A project-layer
action index (`.kittify/missions/book-publication/actions/copyedit/index.yaml`, the shape `init` writes for
software-dev) was accepted silently and had no effect: `directives: []` in the JSON for that action.

Even the rich render is software-worded: "When you are about to apply a code change, replace SELECTED_ID
...", 95 tactics (the built-in software set, with the two publishing tactics among them), and
`Reference Docs: AGENT_PROFILE:implementer-ivan`.

### F4. The step prompt a participant receives carries no pack content [IMPL, runtime]

Every step of both custom mission types rendered the same prompt
(`src/runtime/next/decision.py:795`):

```
# book-publication — copyedit
Perform the `copyedit` step for this Mission according to its charter and spec.
When the step is done, advance with:
    spec-kitty next --agent claude --mission glass-harbour-01M8PAST
```

Not delivered: the inline `prompt:` authored on the step in `mission.yaml`, the step `description`, the org
pack's `mission-steps/book-publication/copyedit/prompt.md`, the bound agent profile, and any instruction to
load charter context. Built-in step contracts carry a `bootstrap` substep that runs
`spec-kitty charter context`; the synthesized contract for a custom step does not.

### F5. Integrity: the required floor has two open sides [IMPL, Python charter]

1. **Shadowing.** A project file `.kittify/charter-packs/directive/libel-review-before-publication.directive.yaml`
   with the same id, `enforcement: advisory` and the intent "Libel review is optional for this imprint
   when the schedule is tight" replaced the required org directive. The doctor printed
   `directive LIBEL_REVIEW_BEFORE_PUBLICATION: project shadowed org (5 replaced, 6 inherited)` and exited 0;
   `consistency-check` said `coherent: true`; `charter context` then served the project text with
   `source: project`.
2. **Removal.** `spec-kitty charter org remove meridian-press` exited 0 and the floor was gone
   (`required_in_force: null`).

[CONTRACT] The service contract has an answer for the first: `policy.yaml` levels `open / extendable /
locked` and `role_pins` (ADR-0012, ADR-0063 as cited in the schema). `meridian-press-svc/policy.yaml`
(libel directive `locked`, role `legal-reviewer` pinned to `legal-reviewer-lena`) validates. The CLI
refuses the `mutability_policy` key and ignores a bare `policy.yaml` (0 errors, 0 advisories).
[UNCERTAIN] Whether the service enforces `locked` was not tested.

### F6. Work definitions: sequences yes, state machines no

- [CONSUMER] The CLI needs **three** separate files for one org-supplied mission type, each read by a
  different subsystem: `mission_types/<id>.yaml` (so it lists and activates),
  `mission-steps/<id>/<step>/step.yaml` (so `mission create` finds a `spec` template; without it:
  "Template configuration for mission type 'book-publication' and artifact kind 'spec' has no configured
  template mapping"), and `missions/<id>/mission-runtime.yaml` (so `next` can run; without it: "Failed to
  start/load runtime run: Mission 'journal-issue' not found"). `charter org validate` reported 0 errors
  at each incomplete stage.
- [IMPL] Guards in the Python runtime are per-built-in-type functions
  (`runtime_bridge_cores.py:590` `_evaluate_research_guards`, `:799` `_evaluate_software_dev_guards`). A
  custom type gets `depends_on` ordering and `requires_inputs` gates and nothing else.
- [IMPL] A gate-only step, the shape `docs/api/missions.md` documents, dead-ends the run:
  `composition failed for book-publication/contract: No step contract found for mission/action
  book-publication/contract` (`contract_synthesis.py:67` skips gate steps; the executor then requires a
  contract). Adding `agent_profile` did not help. Hand-writing a step contract for each gate did.
- [CONTRACT] The service has `lifecycle` (states, transitions, events, guard refs) and `guard` kinds. A
  manuscript lifecycle with a `legal-hold` state and a guarded `clear` transition validates. But a
  mission type cannot use them: `steps/3: Additional properties are not allowed ('transitions',
  'work_package_lifecycle' were unexpected)`.
- [DECISION] ADR-0050 (Accepted) decision 8 says "A step may carry `transitions`" and names
  `work_package_lifecycle` as the binding. The published schema does not carry either.
- [CONTRACT] A guard's `implemented_by` is an executable asset or one of six built-ins, all of them
  software work-package checks (`review-approved`, `spec-kitty-pre-review`, ...). `builtin:libel-cleared`
  is refused. A publishing guard must therefore be a shell script.
- [CONTRACT] Expected evidence is expressible in the service shape: `expected_output_artifacts` with
  `artifact_class: evidence` and `blocking: true` validate, and ADR-0050 decision 13 calls a blocking
  artifact "the simplest built-in guard". Not tested whether anything enforces it.

### F7. Tension is the best-supported of the judgement concepts, and still advisory and partial

- [IMPL] `in_tension_with` plus two `reconciles_tension` edges validate and load. With the reconciler
  deactivated: `Warning: directive:HOUSE_STYLE_CONSISTENCY is in tension with
  directive:PRESERVE_AUTHOR_VOICE. Resolve by: (1) deactivating one side, or (2) activating a reconciler
  that bridges both.` and a `tension_unreconciled` finding in `consistency-check --json`, while
  `"coherent": true` and exit 0. The warning does not include the author's reason.
- [IMPL] At the point of work the tension appears only in `charter context --json`, as a `references`
  entry on the stored-source directive (`HOUSE_STYLE_CONSISTENCY`: `"relation": "in_tension_with",
  "reason": "Uniform style and an author's deliberate idiosyncrasy compete..."`). It is absent from
  `PRESERVE_AUTHOR_VOICE`'s entry, absent from the text render (0 occurrences of "tension" in 802 lines),
  absent from `--include directive:<id>`, and absent for publishing action names (F3).
- [CONTRACT] The service contract intends more: `EffectiveActionContext.tensions` is a required field of
  `ContextTension` items with `source`, `target`, `when`, `reason`, `reconciledBy` (ADR-0045 decision 10).
- The "resolve by deactivating one side" advice is at odds with the relation's own definition ("neither
  is deprecated by the other", `drg/models.py`). [INFERENCE] For "house style vs author voice" the wanted
  outcome is that both stay active and the practitioner weighs them.

### F8. Creed: an accepted concept with no place in today's contracts

- [DECISION] ADR-0014 (Accepted; superseded in part by ADR-0028): value sets, a 100-point budget with a
  rationale per value; "production reads the creed as prose with its rationales" (line 81); "Creed data
  reaches the API after the cutover" (decision 7).
- [INTENT] Charter glossary: "Creed (project): The project's own voice: prose telling agents the intent,
  plus value weights with rationales for heuristics."
- [CONTRACT] No pack schema carries it: `creed.yaml` is `UNMODELLED (file_not_held)`; `impacts` on a
  directive and `ethos` on a profile are refused as additional properties.
- [CONSUMER] The CLI's `charter interview --defaults` asks seven software questions
  (`languages_frameworks`, `testing_requirements`, `performance_targets: CLI operations should complete
  quickly`, `deployment_constraints: Must run on macOS and Linux developer environments`).
  `charter generate --mission-type book-publication` chose `Template set: documentation-default`.
  The generated `charter.md` states it "is NEVER a charter-resolving input"; a creed paragraph added to it
  surfaced only as a heading under "Section Anchors: Creed".

### F9. Lexicons: definable, not contextual in delivery

- [IMPL] The CLI's glossary pack requires unique surfaces within a pack, so "proof" with two meanings is
  two packs. Both load; both show in `activated_glossary_packs`; deactivating the required `legal-lexicon` is refused.
- [IMPL] `charter context --include glossary-pack:legal-lexicon` prints the four terms. Nothing else does:
  0 occurrences of either lexicon or of a definition in the `implement` context (JSON or text) or in any
  step prompt. `--include term:proof`: "Unknown artifact kind token 'term'".
- [IMPL] `vocabulary` edges from `mission_type:book-publication` to a glossary pack validate and load; no
  effect on context was observed.
- [CONTRACT] The service models this directly: glossary contexts (ADR-0049, Accepted), `term:<context>/<term>`
  URNs, `vocabulary` edges from an action to a term. `action:book-publication/legal-read --vocabulary-->
  term:legal/proof` validates. `applies_to` allows `paths`, `languages`, `stacks` only (a `roles` key is
  refused) and is described as "advisory; nothing filters by it".

### F10. Silent acceptance: validation passes where loading fails or drops [IMPL, Python charter]

| Probe | Validator said | What happened |
|---|---|---|
| Project directive in `.kittify/charter-packs/directives/` (plural) | `OK ... 1 artifact(s) passed validation.` | Never loaded: "Unknown directive ID". The project layer reads `directive/` (singular); the org layer reads `directives/`; project step contracts go in `mission_step_contracts/` (plural) |
| Org fragment edges from `action:book-publication/copyedit` | `0 errors, 10 advisories`, exit 0 | The next `charter activate` died with an unrendered `DRGValidationError` traceback (`activate-dangling.log`) |
| `charter org validate` with any errors (first run, 5 errors) | exit 0 in my capture | [UNCERTAIN] the exit code was read after a pipe to `tail`; not re-verified |
| Template `book-publication/rights-clearance-form.md` | listed by `charter list --all` at tier `org` | `charter context --include template:...`: "No template found" |
| `--profile copy-editor-cole` | n/a | "catalog entry not found for directive:HOUSE_STYLE_CONSISTENCY ... Cause: missing_artifact" for three org directives that are active |

## 4. The four lists

### Successful expressions (expressed naturally)

1. Organisation-wide directives with intent, scope, integrity rules, validation criteria. Both contracts.
2. Tactics and procedures with entry and exit conditions (field names differ per side, F2).
3. A required floor per kind, and its refusal on deactivation (F1).
4. Optional guidance: `EMBARGO_DISCIPLINE` activates and deactivates freely.
5. Cascade along `requires` and `suggests`: `Cascade-activated: styleguide/meridian-house-style`,
   `tactic/mechanical-style-pass`; a previously deactivated directive reported "Cleared the exclusion".
6. Tension with a reconciler, including the half-state when the reconciler is switched off (F7).
7. Roles as open tokens (`copy-editor`, `legal-reviewer`); profiles with purpose, focus, avoidance
   boundary, success definition. Profile-to-step binding shows in the Op commit: `op(marketing-lead-mira): publish`.
8. Two mission types with different step sequences; a template that becomes the Mission's first document.
9. Two lexicons defining the same four words differently.

### Refusals (the tooling rejected it)

| What | Error (trimmed) |
|---|---|
| `lenient-adherence` directive without allowances (CLI) | `explicit_allowances must be provided when enforcement is lenient-adherence` |
| Preset naming the pack's own mission types without a fragment node (CLI) | `mission_type_activations id 'book-publication' does not resolve in the offering` |
| `actions` node in an org fragment (CLI) | `unknown kind 'actions': not in the canonical org-pack kind universe` |
| `mutability_policy` in `pack.yaml` (CLI) | `Extra inputs are not permitted` |
| Mission of a type with no template mapping (CLI) | `... artifact kind 'spec' has no configured template mapping` |
| Gate-only step (CLI runtime) | `No step contract found for mission/action book-publication/contract` |
| `next` before synthesis (CLI) | `CHARTER_PREFLIGHT_FAILED: synthesized_drg stale; run spec-kitty charter synthesize` |
| Deactivating a required item (CLI) | `DEACTIVATION_REFUSED_REQUIRED` |
| Step `transitions`, `work_package_lifecycle` (svc schema) | `Additional properties are not allowed` |
| `builtin:libel-cleared` guard (svc schema) | pattern mismatch against the closed built-in list |
| `ethos` on a profile, `impacts` on a directive, `roles` in glossary `applies_to` (svc schema) | `Additional properties are not allowed` |
| Asset id `libel-cleared.sh` (svc schema) | id must be a kebab slug |

### Unsupported concepts (no place in the contracts as published)

1. **Creed / value weights** (F8). Decided, not yet contracted.
2. **Profile ethos** as a field. In the glossary, not in the schema.
3. **Obligation as something discharged.** No concept ties "this directive is required" to "this evidence
   must exist before this transition". The pieces exist separately on the service side (guard, blocking
   artifact, must-have preset item) and are not linked to a directive.
4. **Who may answer a gate.** No role or authority on a decision input (CLI); `role_pins` pins a profile
   to a role but nothing found says a role must perform a transition.
5. **A domain lifecycle on a mission type** (F6): states such as `legal-hold` cannot be attached.
6. **Context-dependent term resolution**: nothing selects the legal sense of "proof" for the legal reviewer.
7. **Non-software styleguide scope**: the enum is `code, docs, architecture, testing, operations,
   glossary` on both sides. House style had to be `docs`.
8. **Precedence between a value preference and an obligation.** "No weighting displaces libel review"
   could only be written as prose inside the creed directive.

### Necessary workarounds (expressible only by bending something)

1. Creed written as a project-layer `advisory` directive with the weights in prose.
2. Mandatory libel clearance modelled as a `requires_inputs` decision gate, plus a hand-written step
   contract so the gate does not dead-end the run.
3. Three parallel files per mission type in the org pack (F6), plus a fragment node of kind
   `mission_types` so the pack's own preset validates.
4. Context-dependent terms as two whole glossary packs.
5. The assessment template mapped to the artifact key `spec`, because Mission creation asks for a `spec`
   template. Its output said `plan_guard: SPEC_NOT_SUBSTANTIVE_OR_UNCOMMITTED` and "Run
   `/spec-kitty.specify <intent>` ... before `spec-kitty plan`" for a book.
6. The whole Mission lives on a git branch `kitty/mission-glass-harbour-01M8PAST` with `target_branch:
   main`; a publishing Mission inherits the software delivery topology.
7. Publishing guard as a shell script asset (service shape).
8. To obtain full guidance text, ask for `--action implement` instead of the real action name.

## 5. Items 7-10: does the participant receive enough to exercise judgement?

Tested by reading what `charter context` returns and what `next` writes to the prompt file.

| Item | In the step prompt | In `charter context` for the real action (`copyedit`, `legal-read`) | In `charter context --action implement` | Verdict |
|---|---|---|---|---|
| 7 Lexicon | no | no | no | Not received. Only an agent that already knows the pack id can fetch it |
| 8 Creed | no | id `MERIDIAN_LITERARY_IMPRINT_CREED` only | full text, among 7 directives and 95 tactics | Received only under a software action name, and only because it was disguised as a directive |
| 9 Mandatory obligation | no | id only; no marker that it is required | full text; "Selected directives ... (source: org)" | The text is reachable; that it is non-negotiable is carried only by the author's own prose |
| 10 Tension | no | no | `--json` only, on one of the two directives; the reconciler directive's text is present | An agent reading the text render sees three directives and no statement that two of them compete |

[INFERENCE] For a participant following the default path (read the prompt, do the step, advance), none of
the four arrives. For one who knows to call `charter context` with the mission's own action name, ids
arrive. The informed-judgement case exists today only for the action names `specify`, `plan`, `implement`,
`review`.

## 6. Discrepancies

| # | Between | Discrepancy |
|---|---|---|
| D1 | published contract / consumer | Pack file shapes disjoint (F2); 33 of 56 CLI-pack files are retired by the contract |
| D2 | accepted decision / published contract | ADR-0050 decision 8 (step `transitions`, lifecycle binding) vs `mission-type.schema.json`, which refuses both |
| D3 | accepted decision / published contract | ADR-0014 creed and ADR-0028 `impacts` vs pack schemas with no place for either (ADR-0014 itself defers the contract) |
| D4 | intent / published contract | Glossary defines Ethos as part of a profile; `agent-profile.schema.json` refuses `ethos` |
| D5 | published contract / consumer | `policy.yaml` mutability levels vs the CLI, which refuses the descriptor key and lets a project shadow a required artifact |
| D6 | published contract / consumer | `org-charter.yaml` retired by the contract ("an activation preset with must-have items plus policy.yaml levels", #431) vs the CLI, which scaffolds it and reads the required floor from it |
| D7 | published contract / consumer | Org fragment node kind `actions` in the schema enum vs refused by the CLI |
| D8 | published contract / consumer | Action context `tensions` with reason and reconcilers (contract) vs one-sided `references` entry in JSON only (CLI) |
| D9 | consumer docs / consumer implementation | `docs/api/missions.md` documents a `requires_inputs`-only step; the runtime blocks on it |
| D10 | consumer / consumer | Project layer directory names: `directive/` singular, `mission_step_contracts/` plural; `charter validate` passes files in a directory the loader never reads |
| D11 | historical naming | CLI help and messages still say "doctrine artifact", "Org Doctrine", "DRG" (legacy naming, reported as found) |

## 7. Limitations and ambiguities

- The service was judged on schemas alone. A schema-valid pack may still be refused by the service's
  closure and reference checks; a schema-invalid one is certainly refused. My classifier is an
  approximation of `file-kinds.yaml` (glob matching; companion claims and Markdown structure not done).
- The pack is small and I wrote it. A more experienced author might find shapes I missed, in particular a
  way to declare action nodes from the project layer (`charter synthesize` writes a project graph layer;
  not explored).
- One agent identity (`claude`) drove every step. Dispatch by profile (`spec-kitty dispatch --profile`),
  work packages, review lanes and consolidation were not exercised for the publishing types.
- The `spec-kitty glossary` commands and any glossary conflict gate were not run.
- Installed CLI revision differs from the pinned one (section 1).
- "Not enforced" statements are about this run's paths. I did not search for an enforcement path that a
  different configuration might switch on.

## 8. Evidence relevant to Wayfinder design sessions

1. **Three meanings of "required" are in play** and only one is implemented in the CLI: cannot be
   deactivated (implemented), cannot be altered (contracted in `policy.yaml`, not in the CLI), must be
   discharged before work proceeds (no contract found that links an obligation to a transition).
2. **Software is in the kernel, not only in the built-in pack**: the four bootstrap action names, the
   `spec` artifact key at Mission creation, the styleguide scope enum, the six built-in guards, the
   interview questions, the git-branch topology and the "apply a code change" wording all sit outside
   any pack.
3. **The judgement concepts have decisions ahead of contracts**: creed (ADR-0014), tension in context
   (ADR-0045 decision 10, contracted, not consumed), step transitions (ADR-0050 decision 8, not in schema).
4. **The point of work is the step prompt**, and for a pack-defined mission type it is a fixed
   seven-line string. Whatever the Charter resolves has, in this run, no carrier to the participant.
5. **A working cross-domain sample now exists** in two shapes (`meridian-press/`, `meridian-press-svc/`)
   with generators, usable as a fixture for further probing.

## 9. Questions requiring Architect judgement

1. Is "mandatory" meant to be a property of guidance (a directive that cannot be removed) or of work (a
   transition that cannot be taken)? The contracts carry the first; item 9 needs the second.
2. Should a tension reach the participant as part of every action context that lists both sides, in the
   readable form and from either side, as the service contract states? And is "deactivate one side" a
   legitimate resolution for tensions that are meant to stay live?
3. Where does the creed live relative to a pack: project-only (as the glossary says), or may an
   organisation ship a default creed or a value set?
4. Is a domain lifecycle (states such as "legal hold") a property of the mission type, of a work package,
   or of the subject of the work (the manuscript)? The lifecycle kind exists; nothing binds it.
5. Should rich context be tied to action names at all, given that a pack may name its own actions?
6. Are contextual lexicons meant to be selected by role, by step, or left to the reader?
7. Is a non-software organisation expected to map its first document onto `spec` and its Mission onto a
   git branch, or are those software-pack concerns that leaked into the core?

## 10. Not verified / could not inspect

- Any behaviour of the Java Charter service (registration, closure, policy enforcement, action context).
- Whether `locked` or `must_have` is enforced anywhere at runtime.
- Whether the service's blocking expected artifacts are checked by any client.
- Exit code of `charter org validate` on errors in the first run (read through a pipe); the later run on
  `meridian-press-svc` did exit 1.
- `spec-kitty dispatch` with publishing profiles; work-package lanes; `accept` and `consolidate`.
- Glossary semantic checks; project-layer declaration of action nodes; `--include-all` beyond one call.
- spec-kitty-pack-composer, wayfinder, quickstart and spec-kitty-events were not read for this assignment.
