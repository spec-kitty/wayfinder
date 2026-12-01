---
title: "R5 — Ecosystem boundaries"
description: Historical research report on which component of the Charter ecosystem actually does what, duplicated authorities and dependencies between components.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 6
  label: "R5 Ecosystem boundaries"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R5 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R5 — Ecosystem boundaries

Operation Rosetta, researcher R5. Read-only reconnaissance. Research evidence, not architecture and not a plan.

Repo shorthand used in references: **charter** = spec-kitty-charter@acb4b140b, **open-packs** = spec-kitty-open-packs@f608be11b,
**composer** = spec-kitty-pack-composer@d40a8bac2, **core** = spec-kitty@5b8f2318c, **events** = spec-kitty-events@1774473df,
**wayfinder** = wayfinder@0c1b32965. "Python charter" = core `src/charter/`. "Java service" = charter `service/`.
Code that still says "doctrine" / "DRG" is quoted as found; it is legacy naming for Charter / Charter Reference Graph.

## 1. Scope and revisions inspected

Read in full or in the cited parts:

- charter: `docs/context/system-context.md`, `docs/context/product.md`, `docs/architecture/overview.md`,
  `strangler-transition.md`, status blocks of `hexagonal-service.md` and `pack-registration-distribution.md`,
  `docs/plans/roadmap.md`; frontmatter and Status of ADRs 0005, 0008, 0010, 0011, 0015, 0016, 0017, 0021, 0029,
  0033, 0034, 0035, 0037, 0048, 0054, 0055, 0064, 0070, 0073, 0075, 0076, 0077, 0082, 0083; Decision sections of
  0005, 0010, 0021, 0033, 0051, 0054, 0055, 0075 (headings or full); `settings.gradle.kts`,
  `contracts/charter/openapi.yaml` (path list), `contracts/packs/file-kinds.yaml` (header),
  `contracts/packs/schemas/` (listing), `contracts/offering/corpus/README.md`, kernel enums `ArtifactKind.java`,
  `NodeKind.java`, `RelationType.java`, `PackLevel.java`; git tags; `packs/open-packs.lock.yaml`.
- open-packs: `packs/README.md`, `charter.lock.yaml`, `.github/workflows/validate-packs.yml` (step list),
  `scripts/ci/validate_pack_schemas.py` and `check_vocabulary.py` (headers), `packs/built-in/pack.yaml`,
  `packs/foundation/` listing and `lifecycles/work-package.lifecycle.yaml`.
- composer: `README.md`, `server/README.md`, `AGENT.md`, `server/cli/validate.go`, `cli/builtin.go` (grep),
  `cli/charter_validate.go` (grep), `pack/types.go`, `pack/scanner.go`, `pack/builtin/interpreter.go`,
  `pack/builtin/file_source.go`, `charter/bundle.go` (head), `pack/metadata.go` (grep); full git log (4 commits).
- core: `src/charter/offering/api.py`, `src/specify_cli/services/policies.py`, `pins/`, `packs/*.source.yaml`,
  import census of `charter.*` from the four outer packages, `src/charter/offering/artifact_kinds.py` and
  `drg/models.py` (enums), `packs/extends.py` (head), `status/transitions.py` (head), core ADRs `2026-10-03-1`,
  `2026-10-16-1`, `2026-10-12-2`, `2026-10-19-1` (status lines and Amendment 2026-10-20),
  `tests/architectural/_baselines.yaml`, `test_runtime_charter_doctrine_boundary.py` (head),
  `tests/charter/conformance/activation_ledger_cases.yaml` (`divergences`).
- events: grep for charter-related contracts only; `diary.py` `Lane`.
- wayfinder: grep for the pack composer only (no hit).

Probes run (all under `probe/r5/`, nothing in `src/` modified) are given inline.

## 2. Findings, by architectural significance

### F1. The Java service is not in the Core CLI's run-time path. Core resolves with the Python charter.

- [IMPL, core] `src/specify_cli/services/policies.py:9-11,57-58`: "Only the write service is launchable today. The
  charter service is recorded for shape only until the charter seam work enables it";
  `CHARTER_SERVICE = ServicePolicy(service="charter-service", scope="worktree", launchable=False, ...)`.
- [IMPL, core] `pins/` holds only `read-service.source.yaml` (an events service). There is no charter-service pin.
  `services/vendor.py:80-88` knows the charter repository as a release source, but nothing is vendored.
- [IMPL, core] No generated client, proxy or shadow exists. `grep -rln openapi src --include=*.py` hits only
  `services/client.py` and `status/write_service_protocol.py` (the events write service). `src/charter` imports no
  HTTP client for a charter service (`requests` is used for org-pack fetch only, `pyproject.toml:84`).
- [INTENT, charter] `docs/architecture/strangler-transition.md` (doc_status draft, updated 2026-11-03), Status box:
  "the service is being built, and no production read goes through it yet. Stage 1, callers on the seam, is done in
  core (spec-kitty#6188) ... stage 2 has not started."
- [INTENT, charter] `docs/plans/roadmap.md`, row 6 and slice E: "Core ingests the contract (phase 2; waits for phase 1)";
  slice E depends on "A released contract". Contract `info.version` is `0.2.0-SNAPSHOT`
  (`contracts/charter/openapi.yaml:4`); tags exist only as release candidates (`contract-charter-v0.2.0-rc.3`,
  `service-v0.1.0-rc.3`, `contract-packs-v0.1.0-rc.2`).

Probe: `grep -n launchable src/specify_cli/services/policies.py; ls pins/` in core.

### F2. Cutover status, per decision record

| Record | Status as stated in the record | What it decides (short) | Observed state |
|---|---|---|---|
| charter ADR-0008 | Accepted 2026-10-18 | Java is a rewrite that replaces the Python charter; Python stays in core as oracle | [IMPL] Python charter is in core, live |
| charter ADR-0010 | Accepted 2026-10-27; switch gate answered by ADR-0059 | Every offering read moves in one switch-over; stages 3+4 ship together; core governs only seam routing; D5 "corpus alone gates" | D5 superseded as acceptance criterion by ADR-0055 D3 [DECISION]; no switch has happened [IMPL] |
| charter ADR-0011 | Accepted, superseded in part by 0034, 0038, 0041 | Seam fails closed, one daemon per worktree, no Python fallback | Not built in core [IMPL]; policy shape only (`_charter_service_args` → `serve --worktree`) |
| charter ADR-0021 | Accepted; D5 gate answered by ADR-0059 | Published contract is the seam; core vendors a generated client behind a routing proxy (in-process / shadow / remote) | No client, no proxy in core [IMPL] |
| charter ADR-0055 | Accepted 2026-11-03 | Phase 1: Java service first, on the `depends_on` resolver; phase 2: core integration; the design, not Python's answers, is the acceptance oracle | Phase 1 reported built (roadmap "Progress"); phase 2 not started |
| core ADR 2026-10-03-1 | Accepted 2026-10-19, with Amendments (narrowed to seam routing) | Staged strangler; CLI-started per-worktree daemon | Stage 1 only |
| core ADR 2026-10-16-1 | Accepted, amended 2026-10-19 (P4 replaced: offering stays in core, replaced in place) and 2026-10-20 (activation switch is a 4.0 deliverable) | Offering first, activation rework | Offering in core; activation in core |
| core ADR 2026-10-12-2 | Superseded 2026-10-19 by charter ADR-0008 and ADR-0010 | (extraction to own repo) | — |

[DECISION] All five charter ADRs named in the brief are Accepted. [INFERENCE] The strangler is between stage 1 and
stage 2 of the table in `strangler-transition.md`: the Java domain exists and serves a contract, and no consumer
other than open-packs CI (F4) calls it.

### F3. "The seam `charter.offering.api`" is described differently by the two repositories

- [INTENT, charter] `system-context.md` edges table: "CLI callers go through the Python seam `charter.offering.api`,
  which calls the service over loopback REST ... They never bypass the seam." `overview.md`: "No caller bypasses it."
- [IMPL, core] `src/charter/offering/api.py:20-27`: "`charter/offering/api.py` exists for the charter facades and the
  wheel, not as a runtime door ... Runtime code under `src/specify_cli/` must NOT `from charter.offering.api import …`
  directly". It exports 11 symbols (`ArtifactKind`, the asset repository and errors, `LANGUAGE_TOKENS`, routing
  `evaluate`/`load` and their result types). No function on it answers "action context", "effective set" or "packs".
- [IMPL, core] Import census over `src/specify_cli`, `src/runtime`, `src/mission_runtime`, `src/glossary`
  (`grep -rhoE "^\s*(from|import) charter[A-Za-z_.]*"`): zero imports of `charter.offering.api`; the reaches go to
  facades (`charter.drg` 80, `charter.activation.api` 61, `charter.activation.pack_context` 40, `charter.bundle` 28,
  `charter.packs` 21 ...). About 25 indented (function-local or `TYPE_CHECKING`) imports reach `charter.offering.*`
  submodules directly, for example `charter.offering.service.CharterOfferingService` from
  `src/specify_cli/cli/commands/_charter_pack_collect.py:256,358,607,1287`.
- [IMPL, core] `tests/architectural/_baselines.yaml:25-26`: 231 frozen reaches from outer packages into
  `charter.activation` internals (shrink-only), and 11 frozen lazy offering imports.

Discrepancy class: intended conceptual semantics (one seam, a transport client behind it) vs consumer implementation
(a symbol manifest plus roughly twenty in-process facade modules, with a frozen baseline of internal reaches).
[UNCERTAIN] Whether the ~25 local imports are all inside the frozen allowlist was not checked case by case.

### F4. Two schema authorities exist for Charter Packs, and they disagree today on the canonical pack source

- [DECISION] charter ADR-0015 (Accepted): this repository is canonical for charter structure, contracts and pack
  schemas; "consumers, core included, adapt". ADR-0017 (Accepted, amended and superseded in part): the pack schemas
  were imported from core's pydantic models as JSON Schema and are now owned in charter.
- [CONTRACT] charter `contracts/packs/schemas/*.schema.json` (28 schemas) plus `contracts/packs/file-kinds.yaml`
  ("Single data authority for the pack vocabulary").
- [IMPL, Python charter] core still validates and loads packs with its own pydantic models
  (`src/charter/offering/packs/pack_validator.py`, `pack_descriptor.py`, `presets.py`, per-kind models).
- [CONSUMER, open-packs] `validate-packs.yml:107-108`: "Packs validate against the spec-kitty-charter pack schemas,
  pinned by commit in charter.lock.yaml, not against the spec-kitty core CLI." `charter.lock.yaml` pins charter
  commit `f6f21e4c0` (a `main` pin by operator ruling of 2026-11-25) and the job runs the Java `pack-doctor` and
  registers every pack through the Java service (`scripts/ci/charter_service_check.py`).
- [CONSUMER, core] `packs/built-in.source.yaml` pins open-packs commit `a79c36318` (2026-10-31);
  `packs/internal.source.yaml` pins `ecda7b00c` (2026-10-21). Open-packs HEAD is 50 commits later (2026-11-29).

**Probe (run):** copy three open-packs HEAD packs to `probe/r5/op/` and run core's validator, CLI 4.0.0rc9:

```
spec-kitty charter pack validate probe/r5/op/<pack> --json
```

| Pack (open-packs HEAD) | Result | Sample errors |
|---|---|---|
| `foundation` | `ok: false`, 50 errors, 68 advisories | styleguide "Input should be a valid string"; paradigm "Extra inputs are not permitted"; procedure "Field required" |
| `built-in` | `ok: false`, 3 errors | `pack.yaml`: "Extra inputs are not permitted"; presets: unknown keys `activated_mission_types`, `activated_routing_catalo…`, `id`, `schema_version` |
| `python` | `ok: false`, 4 errors | `PackDescriptor`: `depends_on` "Extra inputs are not permitted"; agent profile skipped |

[IMPL] So the copies do **not** agree: content that the Java authority accepts (open-packs CI is gated on it) is
refused by the Python authority that every Core CLI user runs. [INFERENCE] Core keeps working because it consumes an
older pinned snapshot; a pin bump to open-packs HEAD would not validate under the Python charter as it stands.
[UNCERTAIN] Not verified whether core's pinned snapshot (`a79c36318`) still passes the Java service.

Related shape change: at core's pin, `packs/built-in/` held all artifacts (per-kind `*.graph.yaml` shards and kind
directories; `git ls-tree a79c36318 packs/built-in/`). At open-packs HEAD `built-in` is a content-free distribution
pack with six `depends_on` entries (`packs/built-in/pack.yaml`; charter ADR-0048 decision 12). [IMPL, Python charter]
`grep -rn depends_on src/charter --include=*.py -l` returns only mission-step files: the Python charter has no
pack-level `depends_on` resolver; its composition primitive is the `extends:` chain
(`src/charter/offering/packs/extends.py:1-9`).

### F5. Concern × component matrix (actual, with intended where it differs)

Legend: **—** = does not do it. "Intended" cites the charter design docs or an accepted ADR.

| Concern | Charter service (Java) | Python charter in Core | Open Packs | Pack Composer | Events |
|---|---|---|---|---|---|
| **Authoring** | [IMPL] Write surface is "functional registration" of whole packs and per-kind artifacts (contract paths `PUT /packs/...`, `/pack-registrations/{id}`; ADR-0026, ADR-0065). `pack-doctor remediate` stamps manifests (open-packs `packs/README.md`). Does not own content text ([INTENT] `product.md` "Not the pack content"). | [IMPL] Project-layer authoring: `charter new`, `interview`, `generate`, `synthesize`, `resynthesize`, `org init`, `pack regenerate-graph` (CLI help, 4.0.0rc9). | [IMPL] Source of record for built-in, internal and 17 more packs (`packs/`). Hand-authored YAML/Markdown. | [CONSUMER] UI to "view, adjust, build, import, and export packs" (`README.md`); stores parsed artifacts in PocketBase. | — |
| **Validation** | [IMPL] One `pack-validation` module on kernel rules, shared by the service and the `pack-doctor` CLI ([DECISION] ADR-0075, ADR-0083). | [IMPL] `charter pack validate`, `charter validate`, `charter bundle validate`, `charter lint`, `consistency-check`, `doctor charter-packs`. | [IMPL] Three layers in CI: its own 1,536-line `validate_pack_schemas.py` (mirrors `file-kinds.yaml`, adds two "house rules"), the Java `pack-doctor`, and registration through the Java service; plus `check_vocabulary.py`. | [CONSUMER] Delegates: shells `spec-kitty doctrine pack validate --json` (`server/cli/validate.go:56-63`) and `spec-kitty charter bundle validate --json`. Own parser sets `parse_ok` per file. | — |
| **Composition** | [IMPL] `depends_on` resolver per level, then levels stack; sibling conflicts refused ([DECISION] ADR-0048, ADR-0055 D2; roadmap 3a "Done 2026-11-03"). | [IMPL] Layer merge built-in/org/project (`offering/drg/merge.py`), `extends:` chain (`packs/extends.py`), `charter pack assemble`. No pack `depends_on`. | [IMPL] Declares composition as data (`depends_on`, `parent_pack` in `pack.yaml`); CI asks the Java service to compose. | [CONSUMER] Reads `extends` from `org-charter.yaml` as an unvalidated parent id (`pack/types.go:51`); composes a "charter bundle" for export (`server/charter/bundle.go`). | — |
| **Distribution** | [DECISION] ADR-0005 (Accepted): "The service owns pack registration and distribution"; "Core is a generated client". [INTENT] `pack-registration-distribution.md` status box still says "design only; none of this design is built yet". [IMPL] registration and git-fetch code exists (`service/packs/.../infra/fetch/git/`). No consumer obtains packs from it. | [IMPL] Actual distribution path: pin lockfiles + `make sync-packs` + `charter pack vendor` fetch from open-packs git with tree digests; built-in ships in the PyPI wheel; org packs via `charter fetch` (`offering/packs/pack_fetch.py`, `requests`). | [IMPL] Publishes by git commit; records tree digests in `packs/<name>.source.yaml`; has `release.yml`. | [CONSUMER] Import from a local path; export ZIP. | — |
| **Activation** | [IMPL] Activation register with selections, exclusions, presets, packs (`/activations/...`; roadmap: "no activation operation answers 501 any more"). Document is `ActivationConfig`, `schemaVersion: 2` ([CONTRACT] `contracts/offering/corpus/README.md`). | [IMPL] Authoritative today: `.kittify/charter/activation.yaml` via `charter.activation.activation_ledger`, engine, cascade, presets (core `CLAUDE.md` "Activation Ledger"; core ADR 2026-10-19-1). | [IMPL] Ships presets (`presets/default.yaml`, `minimal.yaml`). | [CONSUMER] Writes its own `governance.yaml` `selected_<kind>` lists (`charter/bundle.go` `doctrineFieldByKind`), including two keys core "silently ignores" by its own comment. | — |
| **Resolution** | [IMPL] Effective artifacts, graph, tensions, skipped, action context, profile selection, model recommendation (contract paths under `/activations/{id}/...`). Not consumed. | [IMPL] Authoritative today: `charter context --action`, `charter.activation.resolver`, `profile_resolution.py`, `model_task_routing`. | — | [CONSUMER] Calls core: `spec-kitty charter context --action … --json`, `profiles list --all --json` (`server/cli/builtin.go:84-119`). | — |
| **Adaptation** (rendering for harnesses) | [IMPL] Composes the effective step prompt (`.../actions/{action}/prompt`), projects a Contextive file and a taboo list ([DECISION] ADR-0076). MCP adapter deferred ([DECISION] ADR-0007 as cited in `overview.md`). Does not write harness files. | [IMPL] Owns all harness rendering: 12 slash-command dirs + `.agents/skills/` (`src/specify_cli/skills/command_renderer.py`, `pack_skill_renderer.py`, `tool_surface/`), context renderers (`charter/activation/context_renderers/`). | [IMPL] Holds the source prompts and skills that get rendered. | — | — |
| **Operational enforcement** | [DECISION] ADR-0054 (Accepted): the charter checks a guard's declaration at load; "The client enforces: running the guard in a sandbox ... the timeout, the trust check and the verdict." So none at run time, by design. | [IMPL] All run-time gates: WP lane FSM and guards (`status/wp_state.py`, `transitions.py`), move-task gates (`tasks_move_task_gates.py` imports `GateBinding`), consolidation gates. | [IMPL] Declares guards and a lifecycle as data (`packs/foundation/guards/*.guard.yaml`, `lifecycles/work-package.lifecycle.yaml`). | — | [CONTRACT] Holds the `Lane` enum and the reducer (`diary.py:152`). Holds no charter DTO ([INTENT] `system-context.md` "Two contract homes"). |

Where intended ≠ actual, in one line each:

- Distribution: intended in the Java service (ADR-0005); actual in core Python plus git pins.
- Resolution and activation: intended authoritative in the Java service after cutover (ADR-0010; core ADR
  2026-10-19-1 R2 "after the 1.0.0 remote cutover the charter service is authoritative and core's file is the mapped
  local copy"); actual in Python.
- Validation: intended "one answer on every surface" (ADR-0083 title); actual three validators for open-packs content
  plus the Python one in core.
- Enforcement: intended data-declared guards executed by the client (ADR-0054 decision 6: "Core's lane checks are
  built-in guards"); actual hard-coded in core, which does not read the lifecycle or guard files (F7).

### F6. Duplicated semantic authorities

| # | Rule / vocabulary | Copies (where) | Do they agree today? |
|---|---|---|---|
| D1 | Artifact kind vocabulary | (a) Java `ArtifactKind.java` 17 kinds; (b) Python `ArtifactKind` 13 kinds (`artifact_kinds.py:150-162`); (c) `file-kinds.yaml` + schemas (held equal to (a) by `VocabularyEqualityTest`, per its header); (d) composer `pack/types.go` 9 types; (e) open-packs `validate_pack_schemas.py` `KNOWN_KIND_TOKENS` | **No.** Java-only: `glossary`, `mission_type`, `guard`, `lifecycle`, `step_enhancement`, `routing_catalog`. Python-only: `mission_step_contract`, `glossary_pack`. Composer-only spellings: `profile`, `glossary`; composer lacks `paradigm`, `asset`, `skill`, `anti_pattern`. ADR-0077 (Accepted) retires `mission_step_contract`; core's `CLAUDE.md` still lists it as an activatable kind. [IMPL] |
| D2 | Graph node kinds | Java `NodeKind` (incl. `glossary_context`, `term`, `guard`, `lifecycle`); Python `NodeKind` (`drg/models.py:43-`: incl. `glossary_scope`, `glossary`, `glossary_pack`, `mission_step_contract`) | **No.** [IMPL] |
| D3 | Relation vocabulary | Java `RelationType` 14: adds `tension` (bidirectional), `implemented_by`; Python `Relation` 15: has `replaces`, `delegates_to`, `in_tension_with` | **No.** `in_tension_with` vs `tension` follows ADR-0028/0045; `implemented_by` follows ADR-0054. Shared core of 12 tokens. [IMPL] |
| D4 | Pack and artifact schemas | charter JSON Schemas (canonical by ADR-0015/0017); core pydantic models | **No**, proven by the F4 probe. |
| D5 | Pack descriptor / composition semantics | Java `PackDescriptor`, `PackDependency`, `Pep440Range`; Python `pack_descriptor.py`, `extends.py`, `pack_lineage.py` | **No**: `depends_on` is rejected as an extra field by Python (F4 probe). |
| D6 | Activation rules (effective set, required floor, deny) | Java `service/activations`; Python `charter.activation.*` | **Partly.** Core keeps a divergence register: `tests/charter/conformance/activation_ledger_cases.yaml` `divergences:` has 8 rows; `required-on-read` is "logged", `write-time-floor` is "open", six are "ruled". Core ADR 2026-10-19-1 Amendment 2026-10-20: required-and-locked "always active on read" in the service vs core's semantics is "settled before the remote cutover". [DECISION]/[IMPL] |
| D7 | Activation document shape | `ActivationConfig` JSON, `schemaVersion: 2` (charter); `.kittify/charter/activation.yaml` (core) | **Different on purpose.** Core ADR 2026-10-19-1 `contract_document_scope`: "a future anti-corruption layer maps those homes onto the contract's schema". No such layer exists yet. [DECISION] |
| D8 | Pack file classification and manifest rules | charter `file-kinds.yaml` + Java; open-packs `validate_pack_schemas.py` "mirrors that mapping" in Python and adds two house rules | Held together by pinning and review, not by shared code. Agreement not verified. [CONSUMER] |
| D9 | Retired-id / terminology guards | core tests (`test_retired_ids_absent.py`, `test_no_legacy_terminology.py`, `test_transition_guard_shrink_only.py`); open-packs `check_vocabulary.py:1-14` "Keep the rules in step with core's guards" | Manual sync by comment. Not verified. [CONSUMER] |
| D10 | Work-package lifecycle (states, transitions, guards) | open-packs `foundation/lifecycles/work-package.lifecycle.yaml` (9 states, 13 transitions, 5 guard refs); core `status/wp_state.py` (sole authority per `transitions.py:3-7`); events `Lane` enum | State names match the nine lanes (events adds `genesis`, `uninitialized`). Edge-set and guard equality **not verified**. Core does not read the lifecycle file: `grep -rln "\.lifecycle\.yaml\|lifecycles/" src --include=*.py` is empty. [IMPL] |
| D11 | Profile resolution and model routing | Java `profiles`, `routing` modules and contract ops; Python `profile_resolution.py`, `offering/model_task_routing` | Parallel by design (ADR-0008). Agreement not verified; ADR-0055 D3 removes Python's answers as the oracle. |
| D12 | Charter glossary | charter `site/.contextive/definitions.yaml` (ADR-0029, Accepted: "the import from the core glossary is retired"); core `docs/context/*.md`; open-packs `foundation/glossaries/spec-kitty-core.glossary.yaml` | Three homes. Agreement not verified. |
| D13 | Charter bundle schema version | composer constant `specKittyBundleSchemaVersion = 2`, copied from core "verified 2026-08-17" (`server/charter/bundle.go`) | Not verified against core today. |

[INFERENCE] D1–D5 are the expected state of a rewrite-and-replace in mid-flight, but since ADR-0055 D3 the two sides are
no longer held to each other by a conformance corpus, so nothing mechanical bounds their drift except the pins.

### F7. Guards and lifecycles are declared in packs but nothing executes them from the declaration

- [DECISION] ADR-0054 decision 6: core's lane checks "become guard artifacts in the foundation pack with
  `implemented_by: builtin:<id>` ... the client's own code implements them, and a client refuses an id it does not know."
- [IMPL, open-packs] `packs/foundation/guards/` holds `dependency-ready`, `implementation-ready`, `review-approved`,
  `review-ref`, `spec-kitty-pre-review`.
- [IMPL, core] No reader of `*.guard.yaml` or `*.lifecycle.yaml` in `src/` (grep above); core's pinned built-in
  snapshot predates these directories.

Discrepancy class: accepted decision and authored content vs consumer implementation.

### F8. Pack Composer is stale and bound to names that no longer exist

- [CONSUMER] History: 4 commits, last `d40a8ba` on 2026-08-25 (`git log`). README: "under active development".
- [CONSUMER] It consumes, in order of coupling:
  1. the CLI command `spec-kitty doctrine pack validate --json <path>` (`server/cli/validate.go:63`). **Probe:**
     `spec-kitty doctrine pack validate --help` on 4.0.0rc9 → "No such command 'doctrine'". The current command is
     `spec-kitty charter pack validate` (exists, has `--json`). So export validation cannot succeed against the
     current CLI.
  2. the Python package `doctrine` located through the CLI's shebang interpreter:
     `import os, doctrine; print(os.path.dirname(doctrine.__file__))` (`pack/builtin/interpreter.go:121`), then fixed
     subdirectories `tactics/built-in`, `procedures/built-in`, `styleguides/built-in`, `toolguides/built-in`,
     `missions/built_in_step_contracts` (`file_source.go`). Core has no `doctrine` package (`ls src/` → `charter`,
     `glossary`, `kernel`, `mission_runtime`, `runtime`, `specify_cli`), and built-in content is no longer inside the
     Python package tree.
  3. `spec-kitty charter context --action … --json`, `spec-kitty profiles list --all --json`,
     `spec-kitty charter bundle validate --json`, `spec-kitty --version`. These commands exist today. The file notes
     "ASSUMED CLI SHAPES (no live `spec-kitty` sample was available while writing" (`cli/builtin.go:13`). JSON shape
     compatibility not verified.
  4. pack files on disk by filename suffix (`pack/scanner.go:12-23`), including `.step-contract.yaml`, and
     `org-charter.yaml` for identity (`pack/metadata.go:67-98`). **Probe:** in open-packs HEAD,
     `find packs -name org-charter.yaml` → 0; `find packs -name "*.step-contract.yaml"` → 0. Pack identity now lives in
     `pack.yaml` (`pack_id`, `pack_version`), which the composer does not read.
- [CONSUMER] It consumes neither the charter OpenAPI contract nor the Mission Status Read API.
- [INTENT] charter `system-context.md` diagram and `product.md` table, and core `CLAUDE.md`, describe the pack composer
  as a UI that reads the **Mission Status Read API**. wayfinder does not mention it.

Discrepancy class: intended conceptual placement vs consumer implementation; and consumer vs current CLI surface.

### F9. Events holds no charter contract

- [INTENT] charter `system-context.md`: "Charter DTOs never go into spec-kitty-events, and event shapes never go into
  the charter contract."
- [CONTRACT] events: `grep -rli "charter\|doctrine"` over `src/` and `contracts/` finds only a `CHARTER` enum value in
  `decision_moment.py:43`, `charter_override` in `retrospective.py:68`, and fixtures. No kind, pack or activation
  schema. The overlap is D10 (the lane vocabulary) and ADR-0051's `event_registry` kind (Decision text "proposed"
  inside an ADR; its status line was not read).

### F10. Unnecessary dependencies — all [INFERENCE]

| # | Component knows / reaches | Why it looks unnecessary |
|---|---|---|
| U1 | [INFERENCE] Composer derives the interpreter from the CLI's shebang and imports a Python package to find content directories. | It depends on install layout and a module name, not on a contract. Both changed (F8.2). |
| U2 | [INFERENCE] Composer hard-codes core's `selected_<kind>` governance keys and bundle schema version. | A private persistence shape of core, copied by value. |
| U3 | [INFERENCE] Open-packs CI re-implements `file-kinds.yaml` interpretation in Python beside calling the Java `pack-doctor`, which implements the same table. | ADR-0075 packaged `pack-doctor` so one module answers. The script's header keeps "two house rules" as its residue; the rest is a mirror. |
| U4 | [INFERENCE] Open-packs must know core's test file names to keep `check_vocabulary.py` in step. | A content repository tracking a consumer's test internals by comment. |
| U5 | [INFERENCE] Core's outer packages hold 231 baseline reaches into `charter.activation` internals and call `CharterOfferingService` directly. | The charter docs assume a single seam; the facade set is wide and partly bypassed. |
| U6 | [INFERENCE] The Java kernel defines `builtin:` guard ids as "a closed list, versioned with the contract" (ADR-0054 d6) for checks only the client can run. | The service must know the client's internal check names to validate packs. |
| U7 | [INFERENCE] Charter still pins open-packs trees (`packs/open-packs.lock.yaml`: `packs/internal`, `packs/qa` at `1692a3b1d`) although ADR-0070 says charter tests own example packs. | A producer pinning its consumer's content; open-packs also pins charter. Purpose of the remaining lock not verified. |
| U8 | [INFERENCE] Two pins point in opposite directions between core and open-packs (`built-in.source.yaml` header: "open-packs' own built-in.source.yaml records the OPPOSITE anchor, core -> open-packs"). | Provenance history kept as a live lockfile. |
| U9 | [INFERENCE] The core CLI must know how to launch, pin, attest and stop the charter service (`services/` package) to perform a read. | Stated design (ADR-0011, ADR-0034), listed because it makes a governance read depend on a process-lifecycle subsystem. |

## 3. Discrepancies

| # | Between | Statement A | Statement B |
|---|---|---|---|
| X1 | intent vs consumer impl | charter: callers go through `charter.offering.api`, never bypass | core `api.py`: not a runtime door; outer code must not import it (F3) |
| X2 | published schemas vs Python impl | charter JSON Schemas accept open-packs HEAD | core validator refuses the same packs (F4 probe) |
| X3 | accepted decision vs actual | ADR-0005: service distributes; core is a generated client | core distributes by git pin and wheel (F5) |
| X4 | intent docs vs each other | `product.md` "Not hosted ... A remote deployment is not a goal of this repository" | ADR-0034 (Accepted): "a local and a hosted deployment option" |
| X5 | intent docs vs each other | `overview.md` Status: "design only ... first skeleton ... serving three read operations"; `pack-registration-distribution.md` Status: "none of this design is built yet"; `product.md` "Conformance corpus: planned", service "skeleton" | `roadmap.md` Progress: phase 1 built, registration built (PR #501), contract has ~70 paths; ADR-0055 D3 removed the corpus as oracle |
| X6 | intent vs consumer impl | charter and core docs: pack composer reads the Mission Status Read API | composer shells to the CLI and scans files (F8) |
| X7 | accepted decision vs consumer impl | ADR-0054 d6, ADR-0050: lifecycle and guards are declared artifacts the client executes | core FSM is code; files unread (F7) |
| X8 | accepted decision vs Python impl | ADR-0077: `mission_step_contract` retired, steps are the one authoring surface | Python `ArtifactKind.MISSION_STEP_CONTRACT`, activatable (core `CLAUDE.md` kind table) |
| X9 | decisions vs each other (history) | ADR-0010 D5 and ADR-0016: the conformance corpus over core's CLI gates the switch | ADR-0055 D3 supersedes both "as an acceptance criterion"; the per-switch gate is ADR-0059 D1 (BDD `@contract` scenarios + contract tests) |
| X10 | core doc vs charter doc | core `CLAUDE.md`: "The 4.0.0 leg is a frozen seam (`charter.offering.api`) and a green conformance corpus" | charter ADR-0055 D3: the corpus is no longer the acceptance oracle |

## 4. Limitations and ambiguities

- The Java service was not built or run. All statements about what it does come from its contract, design docs,
  module list and enum sources, and from open-packs CI configuration. [UNCERTAIN]
- "Agree today" for D6, D8–D13 rests on documents or was not checked. Only D1–D5 were compared at source level, and
  D4/D5 by an executed probe on three packs out of nineteen.
- The F4 probe ran CLI 4.0.0rc9; core source is at 5b8f2318c. I did not confirm the installed CLI equals that commit.
- Several charter design pages carry status boxes older than the roadmap's "Progress" section (X5). I report both and
  did not decide which is current beyond what code listing shows (16 service modules in `settings.gradle.kts`).
- "Adaptation" is not a term the charter docs allocate explicitly; the row in F5 is my mapping. [INFERENCE]

## 5. Evidence relevant to Wayfinder design sessions

- The only live consumer of the Java service is open-packs CI. The only live consumer of the Python charter is every
  CLI user. The canonical content source is now authored to the former and pinned a month back for the latter (F4).
- The contract already exposes the reads a harness adapter would need (`.../actions/{action}/context`, `/prompt`,
  `/profile-selection`, `/model-recommendation`, vocabulary projections), while all harness file rendering sits in
  `specify_cli` (F5 Adaptation).
- Enforcement is deliberately split: declaration in packs, checking of the declaration in charter, execution in the
  client (ADR-0054). Today the client side is not driven by the declaration (F7).
- Activation has two documents and an explicit, enumerated divergence register in core (D6, D7).
- wayfinder has no entry for the pack composer; the charter and core docs place it under Team Kitty as a Mission
  Status reader, which does not match what the code is (F8).

## 6. Questions requiring Architect judgement

1. Which schema authority binds open-packs content consumed by Core 4.x before the cutover: the charter JSON Schemas
   (ADR-0015) or core's pydantic models? Today each gates a different commit of the same repository.
2. Is the seam the 11-symbol `charter.offering.api`, the facade set (`charter.drg`, `charter.packs`,
   `charter.activation.api`, ...), or the generated client's interface of ADR-0021 D1? The documents use the first
   name for all three.
3. With ADR-0055 D3, what holds the Python and Java kind, relation and schema vocabularies together between now and
   the last switch, or is drift accepted until then?
4. Is the pack composer in scope for 5.0, and if so does it consume the charter contract, the CLI, or the Mission
   Status Read API? The three sources give three answers.
5. Is the work-package lifecycle's authority the pack artifact (ADR-0050/0054), core's `wp_state.py`, or events'
   `Lane`? All three exist now.
6. Should the charter service know client-internal `builtin:` guard ids (U6)?
7. `product.md` "Not hosted" vs ADR-0034: which stands?

## 7. Not verified / could not inspect

- Running the Java service, `pack-doctor`, or any charter contract test.
- Whether core's pinned built-in snapshot passes the Java validators, and whether all 19 open-packs packs fail the
  Python validator (3 probed).
- Edge-by-edge equality of the pack lifecycle, core's FSM and events' reducer (D10).
- JSON shape compatibility of the three CLI commands the composer still can call; the composer's web-ui was not read
  beyond file names.
- Whether the ~25 local `charter.offering.*` imports in `specify_cli`/`runtime` are all covered by frozen allowlists.
- ADR-0059, ADR-0074, ADR-0034 and ADR-0048 decision texts were read only through citations and headings, not in full.
- The status line of ADR-0051 and the content of `client-java/`.
- GitHub issues and PRs cited by the documents (#6188, #13, #501 and others) were not opened.
