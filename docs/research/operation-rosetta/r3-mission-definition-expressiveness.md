---
title: "R3: Mission definition expressiveness"
description: Historical research report on what a Mission definition can express today - lifecycles, transitions, guards, actions, roles, evidence and delegation.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 4
  label: "R3 Mission definition expressiveness"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R3 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R3: Mission definition expressiveness

Operation Rosetta, researcher R3. Read-only reconnaissance. This is research evidence, not architecture and not a
remediation plan.

Question: what can a Charter mission definition express **today, without changing Charter or its consumers**, and
where a capability is missing, which layer is it missing in?

Limitation classes used (one per capability):

- **conceptual**: the intended model does not have the concept;
- **contract**: the model has it, the published schema cannot express it;
- **implementation**: the schema can express it, the Charter service does not honour it;
- **consumer**: Charter stores or serves it, Core's runtime ignores or hardcodes it.

## 1. Scope and revisions inspected

| Repo @ revision | Files actually read |
|---|---|
| spec-kitty-charter @ acb4b140b | `docs/adr/0050` (whole), `0054` (whole), `0032` (Decision and rulings), `0044` (decision 3 and "Dropped" list), `0077` (decisions 1 to 3), status lines of 0018, 0043, 0051, 0052, 0066, 0068, 0069, 0078, 0080; `docs/context/conceptual-model.md` (procedures, mission types and roles, profiles), `docs/context/domain.md` (mission types and steps); `docs/plans/pack-ecosystem-work-breakdown.md` (ordered work tables); `docs/changelog/2026-11-02-guard-and-lifecycle-kinds.md`; `contracts/packs/schemas/{mission-type,lifecycle,guard,asset,step-enhancement}.schema.json` (whole); `contracts/packs/file-kinds.yaml` (guard and lifecycle rules); `contracts/charter/paths/*` (operation list), `contracts/charter/schemas/{MissionStep,NodeKind,ArtifactKindToken}.yaml`, `contracts/charter/scenarios/switch-gate.yaml` (mission rows); `service/missions/.../domain/Lifecycle.java` (header), file listing of the missions domain |
| spec-kitty-open-packs @ f608be11b | `packs/foundation/lifecycles/work-package.lifecycle.yaml`, `packs/foundation/guards/*.guard.yaml`, `packs/foundation/missions/software-dev/software-dev.mission-type.yaml` (first 230 lines), role and evidence counts over all six `*.mission-type.yaml`; and, at the commit Core pins (`a79c36318b7a`, read with `git show`), `packs/built-in/missions/software-dev/{mission.yaml,mission-runtime.yaml}`, `mission-steps/software-dev/implement/step.yaml`, `built_in_step_contracts/review.step-contract.yaml` |
| spec-kitty (Core) @ 5b8f2318c | `packs/built-in.source.yaml`; `src/specify_cli/status/{transitions.py,wp_state.py (structure),models.py (Lane)}`; `src/specify_cli/review/gate_registry.py`; `src/charter/offering/missions/{step_contracts.py,models.py}` (parts); `src/runtime/next/_internal_runtime/{schema.py,workflow_schema.py,discovery.py,engine.py (outline)}`; `src/runtime/next/{runtime_bridge_cores.py:760-900,runtime_bridge_composition.py:262-344}`; `src/specify_cli/mission_step_contracts/profile_defaults.py` |
| wayfinder @ 0c1b32965 | `docs/architecture/coordination-semantics.md` (generic interpreter, recursive composition), `docs/plans/design-sessions.md` (sessions 2 and 6) |

Not read: pack-composer, spec-kitty-events, quickstart; the Java service beyond the missions domain listing.

Terminology note: code and pack files still say `drg/` and "doctrine"; that is legacy naming for the Charter
Reference Graph (CRG) and charter content.

## 2. Findings, by architectural significance

### F1. The intended model is a declared state machine; the published mission-type schema is still a linear list

- [DECISION] ADR-0050 (Accepted 2026-11-02, amended through 2026-11-13) decides that a step may carry `transitions`
  `{to, event?, guard?, on_transition?}`, that absent transitions mean "next in the list", that explicit entries add
  branches and back-edges, that steps and lifecycle states may carry `on_enter` / `on_exit`, and that a step binds a
  per-work-package lifecycle with `submachine: {lifecycle, per: work_package, add_guards?}` (decisions 8 to 11, 15 to
  18). spec-kitty-charter@acb4b140b `docs/adr/0050-…md:255-272, 293-301, 324-328`.
- [DECISION] The same record says under Follow-ups: "Nothing below is applied in this record; each lands in a later
  contract-family PR" (`0050:403`).
- [CONTRACT] `contracts/packs/schemas/mission-type.schema.json` is closed (`additionalProperties: false` at every
  level, lines 6, 95, 143, 171, 331). A `Step` admits only `id, title, description, role, model_tier, prompt_path,
  guidelines_path, expected_input_artifacts, expected_output_artifacts, substeps`. The `steps` description is "The
  sequence: the list order is the run order" (line 380 ff.). No `transitions`, `guard`, `on_enter`, `on_exit`,
  `on_transition` or `submachine`.
- [INTENT] The work breakdown (doc_status: draft) lists this as open item 9, "Mission-type schema: transitions,
  guard entries, actions, the `submachine` field, requirement kinds, `term:` links", size L, not struck through.
  Item 7 (event registry and `emit`) and item 13 (contract sets for guard and lifecycle reads) are also open; item
  8 (guard and lifecycle kinds) is done. `docs/plans/pack-ecosystem-work-breakdown.md:45-51`.
- Probe (reproducible, see section 2 "Probe" below): a step carrying `transitions`, `guard`, `on_enter` or
  `submachine` is REFUSED by the schema.

Classification: **contract limitation** for mission-level transitions, branches, back-edges, step guards, actions
and the lifecycle binding.

### F2. A lifecycle (states, transitions, guards) is expressible as data today, but nothing can bind it and nothing serves it

- [CONTRACT] `lifecycle.schema.json` is published and closed: `initial`, `states[] {id, title, description?,
  terminal?}`, `transitions[] {from (state | list | "*"), to, event?, guard?[]}`. State ids are free tokens
  (`^[a-z][a-z0-9]*([_-][a-z0-9]+)*$`), so the schema does not fix the nine lane names.
- [IMPL] (Charter service) The store loads, round-trips and checks lifecycles: refused when no state is terminal, a
  state is unreachable, one state and event lead to two targets, or a guard entry does not resolve
  (`docs/changelog/2026-11-02-guard-and-lifecycle-kinds.md`; `service/missions/.../Lifecycle.java:19-27`).
- [IMPL] The same changelog: both kinds are "in force with their pack, not activatable, and not served over the API
  until their contract set (work breakdown item 13)". [CONTRACT] The OpenAPI (`contracts/charter`, version
  `0.2.0-SNAPSHOT`) has no lifecycle or guard read; `NodeKind.yaml` says "a guard and a lifecycle are nodes of the
  graph that no read of this contract names"; `ArtifactKindToken.yaml` omits both.
- [CONTRACT] No mission-type field names a lifecycle (F1), so a pack can ship a lifecycle but cannot say which step
  runs it. [IMPL] open-packs ships `packs/foundation/lifecycles/work-package.lifecycle.yaml`; no mission type
  references it (`grep -rn "work-package" packs --include=*.yaml` finds only a glossary sentence).
- [CONSUMER] Core reads no `*.lifecycle.yaml` or `*.guard.yaml`: `grep -rn "lifecycle.yaml\|\.guard\.yaml\|submachine\|implemented_by" src --include=*.py`
  in Core returns no hit for these kinds.

Classification: declaring a lifecycle is **expressible** in the pack contract; binding it to a step is a
**contract limitation**; reading it from the service is a **contract limitation** (no read operation); running it
is a **consumer limitation** (F3).

### F3. The nine-lane work-package lifecycle is hardcoded in the consumer

- [CONSUMER] Core's lane machine is Python: `src/specify_cli/status/models.py:29` (`class Lane(StrEnum)`), and
  `src/specify_cli/status/wp_state.py` holds one state class per lane with `allowed_targets()` and `guard_for()`
  methods (lines 201, 221, 364-677, `_STATE_MAP` at 798). `transitions.py:1-13` states the state objects are "the
  SOLE authority for the transition edge graph" and `ALLOWED_TRANSITIONS` is a derived projection. Neither file
  takes a mission type, pack or charter input (`grep -n -i "mission_type\|pack\|charter"` on both: only docstring
  hits for "work package").
- [DECISION] ADR-0050 states this as known context ("with guards, all hardcoded", `0050:162-169`) and as an intended
  post-cutover change: "Core (post-cutover): run the declared lifecycle instead of `status/transitions.py`,
  evaluate declared guards, send declared emits" (`0050:438-439`). Work breakdown rows C7, C8, C9, C11 carry it,
  under the "Post-cutover" milestone (`pack-ecosystem-work-breakdown.md:132-136`).
- [DECISION] ADR-0050 decision 21: while Core's status events carry lane names, "a lifecycle whose states differ
  from `spec_kitty_events.status.Lane` cannot be used by core without a change on that side. The charter does not
  check this" (`0050:338-340`).
- [IMPL] Probe: the lifecycle open-packs declares has 27 expanded edges; the installed CLI's `ALLOWED_TRANSITIONS`
  has 29; the only difference is `genesis -> planned` and `genesis -> canceled` (Core's `genesis` and
  `uninitialized` lanes are not declared; the declared `initial` is `planned`, where ADR-0050 decision 19 wrote
  `initial: genesis`). So the declared artifact is a faithful transcription of Core's edges, not their source.
  Caveat: the probe ran against the installed `spec-kitty` 4.0.0rc9, not the pinned Core worktree.

Classification: **consumer limitation**. A second lifecycle with other state names is expressible in a pack and
has no effect on Core.

### F4. Guards are declared data that names code; the client evaluates; the declared and running models differ on fail-open

- [DECISION] ADR-0054 (Accepted 2026-11-02, amended 2026-11-13): a guard is an artifact `guards/<id>.guard.yaml`
  with `interface: guard/1` and exactly one `implemented_by`: `asset:<id>` (an executable pack asset) or
  `builtin:<id>` from a closed list of six that "the client's own code implements" (decisions 1, 3, 6; open
  question 1 ruling). A transition names guards as `guard: [{ref, config?, blocking?}]` (decision 2). The service
  checks shape and reference closure at load; "The client enforces" sandbox, timeout, trust and verdict (decision
  4). Guards fail closed (decision 7). ADR-0050 decision 2: "The charter service does not run a machine and does
  not check that a client follows it."
- [CONTRACT] `guard.schema.json:75` fixes the six built-ins by regex: `transition-context-complete,
  dependency-ready, implementation-ready, review-approved, review-ref, spec-kitty-pre-review`.
  `asset.schema.json` carries the `executable` block with `runtime` enum `["python"]` only.
- [CONTRACT] The guard entry exists only in `lifecycle.schema.json` (`$defs.GuardEntry`). The mission-type schema
  and the step-enhancement schema have none, although ADR-0054 decision 2 says "in mission types, lifecycles and
  step enhancements alike" and decision 10 adds `submachine.add_guards`. `step-enhancement.schema.json` admits only
  `prompt_fragments`.
- [DECISION] ADR-0050 decision 13: a blocking expected artifact is the built-in structural guard of a step (entry
  for inputs, exit for outputs). [CONTRACT] This one is expressible (`blocking: true` on expected artifacts).
- [CONSUMER] Core has two guard mechanisms today, both code:
  1. lane guards as in-process `guard_for` methods (F3);
  2. a step-contract `GateBinding{on_transition, handler, handler_kind, fail_open}` resolved by dict lookup in
     `GATE_REGISTRY`, which holds one handler, `spec-kitty-pre-review` on `in_progress->for_review`
     (`src/specify_cli/review/gate_registry.py:126-132`). `handler_kind: asset` "is never executed", and
     `fail_open: false` "must NEVER enable fail-closed behaviour today"
     (`src/charter/offering/missions/step_contracts.py:99-110`).
- [CONSUMER] Mission-step guards in Core are per-family Python functions in `_GUARD_TABLES` for exactly
  `research, documentation, software-dev, plan` (`src/runtime/next/runtime_bridge_cores.py:859-864`). For a family
  not in the table, the blocking expected-artifact names from the manifest are evaluated generically
  (`:867` ff. docstring). That is the one place Core evaluates pack-declared guard data.
- [UNCERTAIN] No guard/1 runner was found in Core (work breakdown C9, #340, is open). Not verified by exhaustive
  search.

Classification: guard on a lifecycle transition is **expressible** as data; guard on a mission-type transition or
via `add_guards` is a **contract limitation**; asset-backed evaluation and fail-closed are a **consumer
limitation**; blocking expected artifacts are expressible and partly honoured (custom families only by data,
built-in families by code).

### F5. Steps name roles, not profiles: contract and service agree; the consumer uses a hardcoded profile table

- [DECISION] ADR-0032 (Accepted, amended 2026-11-12 and 2026-11-14): "Steps name roles, never profiles"; selection
  is role fit, then specialization, then declared fallback, then not found; ties return every candidate; a derived
  pack may pin a role in `policy.yaml`. `operator` is reserved for a human-performed profile (ADR-0078 decision 4).
- [CONTRACT] `mission-type.schema.json:27-36`: `role` is an open kebab token, optional ("absent when any role may
  act"), never `generic`. A step cannot name a profile: probe shows `agent_profile` REFUSED. A substep's
  `delegates_to.kind` excludes `agent_profile` by enum (`:174`).
- [CONTRACT]/[IMPL] The service publishes `selectAgentProfileForStep` and `selectAgentProfile`
  (`contracts/charter/paths/activations_…_profile-selection.yaml`; implemented in
  `service/profiles-edge/.../ProfileSelectionService.java`, existence checked, behaviour not run). Both are marked
  `switch: ready` in `contracts/charter/scenarios/switch-gate.yaml:102-103`.
- [CONSUMER] Core's built-in steps resolve a profile from a hardcoded `(mission, action) -> profile id` table
  (`src/specify_cli/mission_step_contracts/profile_defaults.py:26-48`, for example `("software-dev","review"):
  "reviewer-renata"`); the role is used only as a same-role fallback when the default is unavailable. For custom
  mission types the step's own `agent_profile` (a profile id) is read from the frozen template
  (`runtime_bridge_composition.py:270-335`). `grep -rn "selectAgentProfile\|profile-selection"` in Core `src`: no
  hit. Work breakdown C14 records the adoption as not yet filed.
- [IMPL] In open-packs, the `software-dev` mission type declares a role on 3 of 13 steps (implement, review,
  retrospect); `plan` declares none; `specify`, `plan`, `tasks` have no role, while Core's table assigns
  `researcher-robbie` and `architect-alphonso` to them.
- [CONTRACT] Only one role per step. No expression for "two roles", "reviewer must differ from implementer", or
  RACI. Core's legacy runtime template has `raci` (responsible, accountable, consulted, informed, each with
  `actor_type: human | llm | service`) on steps and audit steps (`_internal_runtime/schema.py:79-102, 359`); the
  Charter schema refuses `raci` (probe).

Classification: "a step requires a role" is **expressible and served**; honouring it is a **consumer limitation**.
Multi-role, separation-of-duty and RACI: **conceptual limitation** in the Charter model as read (see ambiguity A4).

### F6. Expected evidence: artifacts by path are declarable; evidence of a transition is not

- [CONTRACT] An expected output is `{artifact_key, artifact_class, path_pattern, blocking?, template_path?}` with
  `artifact_class` in `input, output, evidence, workflow, runtime` (`mission-type.schema.json:284`), on a step or
  on the type. The check is "in the mission's workspace", a glob. Probe: an `evidence` output with `blocking: true`
  is ACCEPTED.
- [DECISION] ADR-0044 decision 3 (Accepted): inputs are preconditions, outputs postconditions; the class says "what
  the artifact is to the mission" (`0044:244-262`).
- [IMPL] open-packs uses `artifact_class: evidence` 20 times across six mission types; in `software-dev` the four
  evidence entries are type-level and non-blocking (`research.md`, `gap-analysis.md`, `quickstart.md`,
  `data-model.md`).
- [CONTRACT] Nothing declares evidence that is not a workspace file: a review verdict, a reviewer identity, a test
  result, a child outcome. Those sit inside built-in guard ids (`implementation-ready`: "implementation evidence
  present"; `review-approved`: "reviewer's identity and an approving verdict with its reference"), whose meaning is
  Core's code. The guard/1 verdict shape `{verdict, findings[]}` is prose in ADR-0054 decision 4, not a published
  schema ([UNCERTAIN]: no `guard-verdict` schema found under `contracts/`).

Classification: file evidence is **expressible**; typed transition evidence is a **conceptual limitation** (the
model treats evidence as artifact presence plus opaque guards).

### F7. Actions and executable assets

- [DECISION] ADR-0050 decision 16 as amended: an action emits events resolved against an event registry
  (ADR-0051, Accepted) and "may also name a code asset the pack delivers, for the client to run, behind the trust
  policy of #157".
- [CONTRACT] No `emit`, `on_enter`, `on_exit` or `on_transition` in any published pack schema (probe: REFUSED on
  both mission type and lifecycle). No `event-registry` schema exists in `contracts/packs/schemas/`.
- [CONTRACT] An asset can declare `executable {runtime: python, min_version?, entry, args?}`; only a guard can name
  it. [CONTRACT] A substep can carry a `command` string with `inputs {flag, source, optional?}`; this is free text
  for an agent, not an executed action (`mission-type.schema.json` Substep).
- [CONSUMER] Core's event emission for steps is its own code (work breakdown C10 open). Not inspected further.

Classification: **contract limitation** (decided, not in the schema).

### F8. Recursive delegation and composition of mission types: absent from the Charter model

- [INTENT] Wayfinder (doc_status: draft, "intended architecture, proposed"): "A work package may delegate its
  fulfilment to a child Mission. The child's outcome becomes evidence for the parent"; how, and cycle prevention,
  are open (D-06). `docs/architecture/coordination-semantics.md:118-141`.
- [CONTRACT] The Charter schemas have no field for it. Probe: a step `mission_type` or `delegates_to` key is
  REFUSED; a substep `delegates_to.kind: mission_type` is REFUSED (the enum is `directive, tactic, styleguide,
  toolguide, paradigm, procedure`); nested `substeps` are REFUSED ("a flat list, one level deep").
- [DECISION] ADR-0077 decision 2 keeps substeps one level deep; "#513 stays open, narrowed to recursive substeps and
  `DECOMPOSES_INTO`" (`0077:132`). ADR-0050 decision 25: "A new workflow is a new mission type, not an
  enhancement." ADR-0050 decision 18 calls the per-work-package lifecycle a "submachine state, instantiated once
  per work package" with `per: work_package`.
- A search of `spec-kitty-charter/docs` for "child mission", "sub-mission", "nested mission", "parent mission",
  "spawn" found no hit. [INFERENCE] The Charter design documents do not contain the child-Mission concept; the
  nearest constructs are the `submachine` field (a lifecycle, not a mission type), recursive substeps (#513, open)
  and `overrides` / `enhances` between packs (extension, not composition).
- [INFERENCE] `submachine: {lifecycle, per}` is generic in name; whether `per` admits anything but `work_package`,
  or whether a submachine may be a mission type, is not stated in the records read.

Classification: **conceptual limitation** in Charter as documented. It is intent in Wayfinder only.

### F9. Core does not consume the sanitized mission-type shape at all; it consumes the pre-ADR-0044 layout

- [CONSUMER] Core pins open-packs commit `a79c36318b7a` (2026-10-31) for `packs/built-in`
  (`packs/built-in.source.yaml:6`). At that commit the tree holds `missions/<type>/{mission.yaml,
  mission-runtime.yaml, expected-artifacts.yaml, governance-profile.yaml, actions/<a>/index.yaml}`,
  `missions/mission-steps/<type>/<step>/step.yaml` and `missions/built_in_step_contracts/*.step-contract.yaml`
  (probe: `git -C spec-kitty-open-packs ls-tree -r --name-only a79c36318b7a packs/built-in | grep missions/`).
  ADR-0044 retired these eight file families; ADR-0077 retired the step contract.
- [CONSUMER] `grep -rn "mission-type\.\|\.mission-type" src --include=*.py` in Core: no reader of
  `*.mission-type.yaml`. open-packs HEAD `packs/built-in` is now a distribution pack with `depends_on` and no
  `missions/` directory.
- [CONSUMER] Core's legacy runtime template (`_internal_runtime/schema.py:348-398`) expresses things the Charter
  contract deliberately dropped: `depends_on` (a DAG), `requires_inputs` (decision gating), `raci`, `audit_steps`
  with `significance` and `enforcement: advisory | blocking`, a per-step `agent_profile` and `contract_ref`. Core's
  Python step model has `step_type` in `agent, human_in_loop, integration`
  (`src/charter/offering/missions/models.py:98-99`); ADR-0044 drops `step_type` ("always `agent`; a human step says
  `role: operator`") and `depends_on` ("every runtime chain is linear").
- [CONSUMER] Core also has a third format, `WorkflowSequence` (`workflow_schema.py`): `actions[] {action_name, next
  (at most one), terminal, agent_profile, human_in_the_loop, integration, outputs}`, "linear in v1", one shipped
  file `src/charter/offering/workflows/software-dev-default.workflow.yaml`. Its use was not traced.
- [CONSUMER] Work-package behaviour is keyed on names: `mission == "software-dev" or snapshot.wp_driven`, where
  `wp_driven` is derived from the step ids declaring `implement`
  (`runtime_bridge_composition.py:509`; `runtime_bridge_io.py:971`). ADR-0050's intent is "work-package behavior
  from whether a step references a lifecycle" (C11).

[INFERENCE] "Expressible today without changing Charter or its consumers" has two different answers, depending on
whether the pack is read by the Charter service (sanitized shape) or by Core (legacy shape). The two shapes are not
the same language.

### Capability table

"Intended" cites the governing record and its status. "Contract" is the published pack schema and OpenAPI at
acb4b140b. "Service" is the Charter Java service. "Consumer" is Core at 5b8f2318c.

| Capability | Intended | Contract | Service | Consumer (Core runtime) | Classification |
|---|---|---|---|---|---|
| Ordered steps (linear mission lifecycle) | Yes (ADR-0044 d4, Accepted; default of ADR-0050 d9) | Yes: `steps` list order | Stored, served (`getEffectiveMissionType`, `…Step`, switch `ready`) | Runs a linear chain from legacy `mission-runtime.yaml` `depends_on`, not from this shape | Expressible; consumer reads another format |
| Mission-level branches, back-edges, explicit transitions | Yes (ADR-0050 d8 to d11, Accepted) | No: closed `Step`, no `transitions` | Not stored | No; legacy template is a DAG with no back-edge | **Contract** |
| Mission type declares its own states | Steps are the states; `end` reserved (ADR-0050 d11) | Steps only; type-level `states` refused | n/a | n/a | Expressible as steps only |
| Declared lifecycle with its own states and transitions (kind `lifecycle`) | Yes (ADR-0050 d17, Accepted) | Yes: `lifecycle.schema.json`, free state ids | Stored and checked at load; not served ("until their contract set") | Not read; nine lanes are Python classes | **Consumer** (and no service read: contract) |
| Step binds a lifecycle (`submachine`) | Yes (ADR-0050 d18 as amended) | No field | No | Keyed on `software-dev` / an `implement` step id | **Contract** |
| Work-package lanes other than the nine | Yes in principle (ADR-0050 d18 "a type may pick a lighter one"), limited by d21 (lane names shared with events) | Declarable | Stored | Hardcoded `Lane` enum; events carry lane names | **Consumer** |
| Guard as data on a lifecycle transition | Yes (ADR-0054 d2, Accepted) | Yes: `GuardEntry {ref, config?, blocking?}` | Reference and `config` checked at load | Not read | **Consumer** |
| Guard on a mission-type transition; `add_guards` | Yes (ADR-0054 d2, d10) | No | No | No | **Contract** |
| Guard implementation as pack code (asset, guard/1) | Yes (ADR-0054 d1, d4, d5) | Yes: `implemented_by: asset:<id>`, asset `executable` (python only) | Checked at load; never run (by design, ADR-0050 d2) | No runner found; `handler_kind: asset` inert | **Consumer** |
| Guard implementation as client built-in | Yes: closed list of six (ADR-0054 d6) | Yes: regex enum | Checked | Equivalent predicates exist as `guard_for` methods, not keyed by these ids | **Consumer** |
| Fail-closed guards, per-entry `blocking`, `on_indeterminate` | Yes (ADR-0054 d7, d8) | Yes | Stored | Gate handlers unconditionally fail-open | **Consumer** |
| Blocking expected input/output artifacts as step guards | Yes (ADR-0050 d13) | Yes | Stored, served | Per-family Python for the four built-ins; data-driven only for other families | Expressible; partly **consumer** |
| Actions: emit events on enter, exit, transition | Yes (ADR-0050 d15, d16; ADR-0051, Accepted) | No | No | Own code | **Contract** |
| Actions: run a pack code asset | Yes, behind trust (ADR-0053 d17) | No (an asset is nameable only by a guard) | No | No | **Contract** |
| Templates as step assets | Yes (ADR-0044) | Yes: `template_path` on outputs; prompt and guidelines companions | Served (skeleton, step, prompt reads) | Reads legacy template files | Expressible |
| Step requires a role, not a profile | Yes (ADR-0032 d1, Accepted) | Yes: `role`; `agent_profile` refused | `selectAgentProfileForStep`, switch `ready` | Hardcoded `(mission, action) -> profile` table; legacy steps name a profile id | **Consumer** |
| Role pin, fallback, tie reporting | Yes (ADR-0032 d3, d4, d8, d9; ADR-0068, 0078) | Yes (policy file, profile fields, selection read) | Implemented (not run here) | Own weighted selection (per work breakdown C14); not verified in code | **Consumer** |
| Several roles on a step, separation of duty, RACI | Not found in Charter records | No | No | Legacy runtime has `raci` and audit steps | **Conceptual** (see A4) |
| Human step | `role: operator`, `performer: human` (ADR-0078 d4) | Yes via role | Selection honours performer (not run) | Legacy `step_type: human_in_loop`, RACI `actor_type: human` | Expressible; **consumer** differs |
| Expected evidence as workspace files | Yes (ADR-0044 d3) | Yes: `artifact_class: evidence`, `blocking` | Stored, served | Presence checks for named artifacts | Expressible |
| Typed evidence of a transition (verdict, reviewer, test result, child outcome) | Not found as a declared shape; folded into built-in guard ids | No | No | In Core status events and guard code | **Conceptual** |
| Substeps with delegation to guidance artifacts | Yes (ADR-0077 d2, Accepted) | Yes, one level, six guidance kinds | Stored, served, `scope` edge checked | Reads legacy step contracts with the same fields | Expressible |
| Recursive substeps | Open (#513) | No | No | No | **Conceptual** (undecided) |
| Work package delegates to a child Mission; mission type composes another | Wayfinder intent only (draft); not in Charter records | No | No | Not found | **Conceptual** |
| Extend another pack's step without copying | Yes: add-only enhancement (ADR-0050 d22, ADR-0066) | Prompt fragments only; guards and emits not in schema | Prompt fragments composed (`getEffectiveStepPrompt`) | Not verified | Partly expressible; guards and emits **contract** |
| Force / bypass rules | Deliberately not declared (ADR-0050 d20) | No | No | Core's `force`, two unforceable refusals | **Conceptual**, by decision |

### Probe

```
python3 /tmp/claude-0/-home-user/8e7878bc-ed16-58f9-9a0e-caec07f98b23/scratchpad/rosetta/probe/r3/probe.py \
  /tmp/claude-0/-home-user/8e7878bc-ed16-58f9-9a0e-caec07f98b23/scratchpad/rosetta/src
```

It validates small documents against the published JSON Schemas with `jsonschema` (draft 2020-12). Output observed:
step `transitions`, `guard`, `on_enter`, `submachine`, `agent_profile`, `depends_on`, `raci`, `mission_type`,
`delegates_to` REFUSED; step `role` ACCEPTED; substep delegation to `mission_type` REFUSED; nested substeps
REFUSED; blocking evidence output ACCEPTED; type-level `states` REFUSED; a custom two-state lifecycle with a
non-blocking guard ACCEPTED; lifecycle `on_enter`, `on_transition`, transition `role` REFUSED; the open-packs
work-package lifecycle ACCEPTED. The probe tests schema shape only, not the service's load-time semantic checks.

## 3. Discrepancies

| # | Between | What differs |
|---|---|---|
| D1 | Accepted decision vs published contract | ADR-0050 d8 to d18 and ADR-0054 d2, d10 describe transitions, guards, actions and `submachine` on a mission type. The mission-type schema has none. The ADR itself says they land later; the schema's own description still cites only ADR-0044. |
| D2 | Contract vs service API | Guard and lifecycle are pack kinds with schemas and load checks, yet no API operation reads them; a client of the service cannot obtain the declared machine. |
| D3 | Contract vs consumer | The lane machine, its guards, the gate registry, step guards for the four built-in types and the step-to-profile mapping are code in Core. The declared lifecycle mirrors Core; Core does not read it. |
| D4 | Decision vs consumer | ADR-0054 d7: guards fail closed. Core: every gate handler is fail-open and `fail_open: false` is inert. ADR-0054 names this reversal as a known negative consequence. |
| D5 | Decision vs pack content | ADR-0050 d19 says the shipped lifecycle has `initial: genesis`; open-packs declares `initial: planned` and no `genesis` state. ADR-0054's ruling names six built-ins; open-packs ships five guard files (no `transition-context-complete`; the lifecycle description says it "does not declare" those checks). |
| D6 | Intended semantics vs pack content vs consumer | Steps name roles (ADR-0032). open-packs `software-dev` names a role on 3 of 13 steps and `plan` on none; Core assigns named profiles to `specify`, `plan`, `tasks`. So for those steps the declared model says "any role may act" while the running system uses a fixed profile. |
| D7 | Historical vs current shape | Core's legacy formats carry `depends_on`, `raci`, `audit_steps`, `step_type`, `requires_inputs`, per-step `agent_profile`. ADR-0044 dropped each for a stated reason (derived, core-coded, or "not the type's to say"). The newer Charter model is narrower here on purpose; this is not evidence against it, but these behaviours currently have no declared home. |
| D8 | Wayfinder intent vs Charter records | Wayfinder: Charter determines "lifecycle, transition requirements, guards and assets" and holds hierarchy policy; child-Mission delegation is the one composition mechanism. Charter's records hold no child-Mission concept and no hierarchy policy. |
| D9 | Decision text vs later ruling | ADR-0050 Status says an absent list means "all"; its 2026-11-07 amendment reads it as "none" (ADR-0053 d10). Reported as the record states it. |

## 4. Limitations and ambiguities

- A1. [UNCERTAIN] "Mission lifecycle" has no separate artifact. In ADR-0050 the mission's machine is the step list
  of the mission type, and the `lifecycle` kind is described only as a per-work-package submachine. Wayfinder speaks
  of "Mission lifecycles and work-package lifecycles" as two configurations. Whether a Mission's own status
  (for example accepted, consolidated, canceled) is meant to be a declared lifecycle is not stated in the records
  read.
- A2. [UNCERTAIN] Event tokens on transitions are "a free token the client interprets". The open-packs lifecycle
  uses `claim, start, start_review, approve, complete, changes_requested, reset, block, cancel`, and one transition
  (`in_progress -> for_review`) has no event, which counts as `next`. Core moves lanes by target lane
  (`move-task --to <lane>`), not by event. How an event maps to a client command is undeclared.
- A3. [UNCERTAIN] The guard/1 input ("the mission type, the step or lifecycle, from, to, on, the work-package id,
  the repository root, the changed files, config") is prose; the changed-files input was "left open by the
  operator". No machine-readable schema for input or verdict was found.
- A4. [UNCERTAIN] I classified multi-role, separation-of-duty and RACI as conceptual because no Charter record read
  mentions them. I did not read every ADR (0001 to 0083); ADR-0078 and the profile schema were read only in part. A
  profile-side concept (for example the self-review protocol in `AgentProfileSelfReviewProtocol.yaml`) may cover
  part of it.
- A5. The capability "expressible today" depends on which reader is meant (F9). A pack valid for the service
  (sanitized shape) is not what Core at 5b8f2318c loads, and the reverse.
- A6. [UNCERTAIN] ADR-0043 is `Proposed`, not accepted; nothing in this report rests on it.
- A7. The Core lane probe ran on the installed CLI (4.0.0rc9), not on the pinned worktree; the worktree's
  `wp_state.py` was read but not executed.

## 5. Evidence relevant to Wayfinder design sessions

| Session question | Evidence from this report |
|---|---|
| 2.1 How many lifecycles does a Mission have | Charter's decided model has two levels: the step machine of the mission type, and a `lifecycle` submachine "instantiated once per work package" (ADR-0050 d18). One lifecycle "can serve several types". Only the second is a reusable artifact (A1). |
| 2.2 Terminality, leaving a terminal state, cancellation | The lifecycle schema has `terminal` on states and the service refuses a lifecycle with none; "a terminal state has no transition out". Leaving a terminal state is Core's `force`, deliberately undeclared (ADR-0050 d20). Cancellation is an ordinary declared transition (`"*" -> canceled`), not a floor concept. No "fulfilled vs unfulfilled" marker exists on a terminal state: `done` and `canceled` are both just `terminal: true`. |
| 2.3 Declared state vs current state | Matches ADR-0050 d1 and d2: Charter declares, the client runs. Charter stores no run state. |
| 2.4 Definition revision binding | Core freezes the template per run (`MissionRunSnapshot.template_hash`, `_freeze_template`). Charter has pack versions and fingerprints; no record read ties a running Mission to a definition revision. |
| 2.5 Who notices a definition that cannot work | The service checks, at load: a terminal state exists, every state is reachable, no (state, event) has two targets, guard references and config resolve. It does not check that a terminal state is reachable from every state, and has no view of work-package dependency deadlock (not its concept). |
| 2.6 Tasks and work packages | Charter has steps and substeps (one level). "Work package" appears only as the `per:` unit of a submachine and in lane names. "Task" is not a Charter kind. |
| 3.x Guards, pending transition | Guard verdict is three-valued (pass, fail, could not evaluate) with `on_indeterminate`. No concept of a pending transition: a guard is synchronous, bounded by `timeout_seconds` (max one day). |
| 4.x Outcomes, evidence | Evidence is workspace-file presence plus opaque guard verdicts (F6). |
| 6.1 to 6.5 Recursion | No child-Mission construct, no parent or depth policy, no cycle rule in Charter (F8). Nearest: `submachine` (lifecycle only), #513 recursive substeps (open). |
| INV-01 (no engine-owned state names) | Today the names are engine-owned in Core, and shared with `spec_kitty_events.status.Lane` (ADR-0050 d21). The six `builtin:` guard ids are also client-owned vocabulary fixed in the contract. |

## 6. Questions requiring Architect judgement

1. Is a Mission's own lifecycle meant to be the step list of its mission type, a declared `lifecycle` artifact, or
   both? (A1)
2. Does `submachine.per` stay `work_package` only, and may a submachine ever be a mission type? This is the nearest
   existing hook to child-Mission delegation. (F8)
3. Should the closed `builtin:` guard list (client code named in the Charter contract) be read as compatible with
   "the engine does not intrinsically know" software-development vocabulary, given that five of six ids are
   review- and implementation-specific? (F4, INV-01)
4. ADR-0044 dropped RACI, audit steps, `step_type` and step-level decisions as "core-coded behavior no pack can
   define". Are these meant to return as declared concepts, stay in the engine, or go? (D7)
5. Is a step with no `role` ("any role may act") the intended reading for `specify`, `plan`, `tasks`, or a gap in
   the shipped packs? (D6)
6. Is typed transition evidence (verdict, reviewer, child outcome) a Charter concept to declare, or does it stay
   inside guard implementations? (F6)
7. Which reader defines "today": the service's sanitized shape or Core's pinned legacy layout? (F9)

## 7. Not verified / could not inspect

- The Java service was not run. Statements about its behaviour come from its docs, changelog, contract and class
  headers; `ProfileSelectionService` and the lifecycle load checks were not executed.
- Whether Core reaches the service's mission-type reads through `charter.offering.api` at runtime: not traced.
  Only the absence of `*.mission-type.yaml` readers and of `selectAgentProfile` callers was checked by grep.
- Core's own profile selection algorithm, `WorkflowSequence` usage, event emission, and the absence of a guard/1
  runner: not traced in code.
- ADRs other than those listed in section 1, `docs/architecture/{descriptor-schemas,behavior-and-scenarios,
  logical-model}.md`, `docs/architecture/pack-schemas/*`, the glossary, ADR-0018 (action context) body, ADR-0051
  and ADR-0052 bodies: not read. The event registry finding rests on the work breakdown and the schema directory.
- spec-kitty-pack-composer, spec-kitty-events (`status.Lane`), and the quickstart repository: not inspected.
- The `qa` pack's retired `states` / `transitions` block (ADR-0044 mentions it) was not looked up in history.
