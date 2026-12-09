---
title: "Operation Crime Scene: charter mechanisms and governance matrix (CS5)"
description: Working file of the charter stream - mechanisms and what each guarantees, the full governance-to-behaviour matrix and the ossification sample.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 35
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** A working file of the charter research stream: mechanisms, assurances and the full governance-to-behaviour matrix. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `work/cs5-mechanisms.md` (sha256 `657f843d8034` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.
>
> Settings of `spec-kitty-charter` described below (branch protection, merge bypass, dependency verification) are as observed on 8 December 2026; check current settings.

# CS5: mechanisms, assurances and governance-to-behaviour (spec-kitty-charter)

Read-only forensic analysis of `/home/user/spec-kitty-charter` at `174a07290` (2026-12-08). Nothing was edited,
committed or filed. Every claim cites a file, commit, issue or PR. Each judgement is labelled as an inference where it
is one.

## 0. Method, sources and limits

- **Sources read.** `.kittify/charter/charter.md`, `.kittify/charter/charter.yaml`, and the generated tactics under
  `.kittify/charter/generated/tactics/` (the "how we apply" layer). Also `AGENTS.md`,
  `docs/development/{issue-tracker,cloud-session-setup,code-style-and-conventions}.md`, ADRs 0001 to 0085,
  `docs/conformance/*`, `.github/workflows/*`, `build.gradle.kts`, `build-logic/`, `config/checkstyle/*`,
  `gradle/verification-metadata.xml` and `scripts/docs/check_docs.py`. On the service side: `RefusalHandler`,
  `RefusalCode`, `CharterRefusalCode.yaml` (`x-refusal`), the refusal tests, `HexagonalArchitectureTest`, `SwitchGate`,
  `contracts/charter/scenarios/switch-gate.yaml`, the activations module, and
  `docs/plans/engineering-notes/codebase-assessment-2026-11-20/` (the prior "crime scene" assessment).
- **Governance packs.** `packs/internal` and `packs/qa` are not committed. `./gradlew syncPacks` copies them from
  spec-kitty-open-packs at `openPacksRef=1692a3b1`, and `packs/open-packs.lock.yaml` holds their digests. I read
  open-packs at that pin from a read-only blobless clone in `work/open-packs`:
  - `packs/foundation/procedures/adversarial-squad-deployment.procedure.yaml`;
  - `packs/internal/procedures/semi-auto-delivery.procedure.yaml`;
  - the QA severity term in `packs/qa/glossary_packs/qa-glossary.glossary-pack.yaml`.
- **Quantitative proxies.** These come from the cached `work/pulls_all.json` (279 PRs) and `work/issues_*.json`
  (419 issues, 698 numbers with PRs), plus `git log`.
- **Limits.** No PR review comments were read, so the "Independent adversarial review (agent)" comments were not
  verified. No CI run logs were read: CI durations and outcomes come from the 2026-11-20 assessment and from workflow
  comments. Branch-protection settings were not read, so `pr_approvals: 1` is not verified. ADR-0084 and ADR-0085 are
  read and used as facts, not critiqued.

Classification vocabulary:

- **Guarantee:** the mechanism itself makes the property true, or fails the build when it is false.
- **Compensation:** it exists because another mechanism or platform cannot hold the property.
- **Proxy:** it measures an observable that correlates with the property but is not the property.
- **Redundant:** it restates a guarantee that is held elsewhere. Defence in depth with distinct failure modes is noted
  as such, and is not counted as redundant.

## 1. Verdict overview

| # | Mechanism | Guarantee it claims | Authoritative point | Verdict |
|---|---|---|---|---|
| a | Activation documents | An activation's effective charter follows its stored document; writes serialised; closure composes before store | `activations.domain` (`DocumentRules`, `CascadeRules`, `PresetRules`) + `WriteCoordination`; ADR-0084 makes the service store the record | **Guarantee** (domain rules); **redundant-with-parity** (ActivationConfig JSON Schema mirrored in OpenAPI); **explicit non-guarantee** on local/service consistency (ADR-0084 D4) |
| b | Deny-list / deactivation / removal | A user's deactivation persists; required/locked artifacts are never subtracted; removal ≠ deactivation | Read-time precedence in `EffectiveReadService`; write-time `409 artifact_required` in `DocumentRules` | **Guarantee** at read time; write refusal is **defence in depth** (distinct failure mode: packs change after write, ADR-0059 D4). ADR-0030 derived-pack removal is **decided without an enforcement point** (representation open) |
| c | Refusal semantics | Each refusal code has one contract-declared status (per operation where declared) and the service answers it | Hand-written `RefusalHandler.StatusByCode` + `STATUS_BY_OPERATION` tables; contract `x-refusal` | **Duplication compensated by parity proxies**: status parity is checked only for refusals a scenario provokes (`ReadConsistencySteps` `@After`); `raised` parity is structural (`ReservedRefusalCodesTest`) |
| d | Conformance corpus (ADR-0016) / divergence register / scenarios / round trip | Service answers match the charter's model; pack YAML round-trips by meaning | `@contract` scenarios (1,044 in 94 features) + `switch-gate.yaml` (`SwitchGate`); `:pack-validation:wholePackRoundTrip` via `CI gate / gate` | Corpus harness over core: **never built, demoted** (ADR-0016 amendment 2026-11-03, ADR-0059 D1). Divergence register (118 entries): **informational, its gating consumers gone**. Scenarios + switch gate: **guarantee of declared-status coverage, proxy for behavioural fidelity**. Whole-pack round trip: **guarantee** (on charter's own example packs), with per-kind round-trip tests in `check` as **defence in depth** |
| e | Service-authority seam with core | Core switches an operation only when it is ready; contract evolves by its versioning rules | Here: released contract bundles, oasdiff breaking check, switch-gate register. In core: routing proxy, fail-closed daemon (ADR-0011/0021) | **Guarantee** for contract compatibility (oasdiff + release gate). Switch readiness is a **proxy** (status coverage). Runtime fail-closed lives in core, **not verifiable here** |
| f1 | `verifyAll` + `CI gate / gate` (ADR-0023) | Nothing merges unless every triggered group passes | `ci.yml` `gate` job (fail closed) | **Guarantee** of the required check; path regexes that mirror each workflow are **compensation** for GitHub's path-filter limitation, themselves guarded by `test_change_detectors.py` after #579 (a silent gate skip) |
| f2 | ArchUnit (ADR-0006) | Onion layering, slice isolation, ports in domain | `HexagonalArchitectureTest` (2,622 lines, 99 tests, every rule with a known-bad control) | **Guarantee** of the layering; port identity by `*Repository`/`*Gateway` suffix is a **proxy**; some rules pin concrete FQNs (**incidental**); no package-cycle rule (two cycles exist, assessment L2 F7) |
| f3 | Checkstyle / Spotless / Error Prone / NullAway / doclint | Format, method complexity, null safety, Javadoc validity | `verifyAll` (`charter.hand-written`) | Format and null-safety: **guarantee**. Complexity limits: **proxy** for changeability; the weight moved to class level (7 classes > 1,000 lines). Exception register: **proxy that reads cleaner than the code** (0 entries; 6 inline suppressions in main) |
| f4 | `check_docs.py` (8), markdownlint, cspell, lychee | Docsite integrity, vocabulary, freshness | `docs-cleanliness.yml` via the gate | Structure, links, orphans, ADR and changelog checks: **guarantee** (structural). `terms`: **guarantee** of vocabulary. `freshness`: **proxy** (date), never able to fire yet. markdownlint: **advisory** (ADR-0023), although the charter lists it as a gate. lychee: nightly and **report-only** |
| f5 | Whole-pack gate (ADR-0023 extension, epic #186) | See d | `whole-pack.yml` called by `ci.yml` | **Guarantee**. Its known-failure, expected-red and exclusion lists are **compensation** machinery, now all empty |
| f6 | Mutation floor (ADR-0062) | Large test-strength regressions are noticed | `mutation-testing.yml` weekly; `checkMutationFloors`; alert issue | **Proxy** (ADR-0062 says so itself), plus **compensation** for not running PIT per PR. The governance around when PIT may run is half **redundant** with the `MutationIsolation` build guard |
| f7 | SonarCloud (ADR-0058) | Security and reliability signal | `sonar.yml` nightly, report-only | **Proxy/redundant** with Checkstyle and Error Prone. It failed every night with no named condition (assessment L4 F2), so its assurance was nil at the time |
| f8 | CPU-time budgets (ADR-0057) | Performance regressions are seen | `timing-nightly.yml`, report-only, pull-only | **Proxy** (it measures the runner as much as the code). It was dead for days unnoticed (assessment L4 F1), and #644 fixed part of that |
| f9 | Dependency verification | No unverified dependency enters the build (PROJECT_002, non-negotiable) | `gradle/verification-metadata.xml` (strict SHA-256, `verify-metadata`) | **Guarantee** for Maven artifacts (trust on first use, since `origin="Generated by Gradle"`). **Not** for the Gradle wrapper distribution (no `distributionSha256Sum`), signatures (`verify-signatures=false`) or `npx` tools |

## 2. Mechanisms in detail

### a. Activation (service/activations; ADR-0020, 0030, 0059, 0076, 0084, 0085)

- **Guarantee.** An activation is a stored, closed document (`ActivationConfig`, schemaVersion 2) keyed by an opaque
  `activationId` (ADR-0020 D2/D4).
  - The effective charter is derived from that document over the composed closure.
  - A write is stored only once its closure composes with it (the `ACTIVATION_WRITES` list in `RefusalHandler`, C38).
  - Writes take `If-Match` on the revision (ADR-0059 D5).
  - "Absent means none" (ADR-0013 amendment 2026-11-05, DIV-203).
  - ADR-0084 D1: the service's stored document is the authoritative active charter, and a client's local copy never
    competes.
- **Authoritative enforcement.** In `service/activations` (15.2k main LOC, 90 test files with 22.2k LOC):
  - domain rules in `activations.domain` (`DocumentRules`, `CascadeRules`, `PresetRules`, `StaleIds`);
  - application orchestration (`ActivationWrites`, `WriteCoordination`, `EffectiveReadService`);
  - the storage codec (`ActivationFileCodec`).
- **Overlap.**
  - The contract: the closed JSON Schema `contracts/offering/schemas/ActivationConfig.schema.json`, mirrored in the
    OpenAPI. ADR-0020 amendment 2026-10-31: "three checks keep the two equal". This is redundancy compensated by parity
    checks.
  - Scenarios `activation-*.feature`.
  - The divergence register (DIV-201..245).
  - ArchUnit.
  - The mutation floor (`activations` 85, margin 37).
  - The single-replica rule (ADR-0061), which keeps the write lock in the JVM.
- **Why it was added.** Core had a defect: deactivations were lost on upgrade, seeding and regeneration (ADR-0013,
  #62–#67). ADR-0020 then split offering from activation, and ADR-0059 settled the cascade and staleness.
- **Authority churn.** The authority over the activation state moved three times:
  - ADR-0013 D1: the local ledger is the single authority;
  - ADR-0033: the local file is the source of truth, and "local wins";
  - ADR-0084 (2026-12-05): the service store is the record.

  Each move was made by amendment notes in place. ADR-0020 carries 11 dated amendment markers, and ADR-0059 carries 17.
- **Removal consequence.** Without the domain rules, the effective charter would not follow the document, which is
  PROJECT_002 failure (1). Without the schema/OpenAPI parity checks, the two schema copies could drift silently.
- **Deliberate non-guarantees (counter-evidence: honest scoping, not a gap).**
  - ADR-0084 D3/D4: the response to a discrepancy is the operator's decision, case by case.
  - ADR-0084 D4 leaves unallocated who keeps local copies and who detects discrepancies, so no mechanism exists for
    local/service consistency, by design.
  - ADR-0061 declares a second replica *unsupported*. Nothing enforces it; it is a documented operating constraint.
  - `ActivationFileCodec` still reads version 1 documents and upgrades them in memory. The 2026-11-10 rule says "no
    reading of the old shape beside the new one". Whether that rule covers persisted service state (a data migration)
    or only authored pack shapes is **ambiguous in the rule**. The assessment (F6) records that "none has a ruling".
- **Burden.** The largest application class outside packs is `EffectiveReadService` (1,435 lines; CCN 45 → 101 in a
  week, assessment hotspot 8). Four mirror layers carry effective reads (assessment L2 F5). The amendment-in-place
  practice makes ADR-0020 (744 lines) and ADR-0059 (573 lines) costly to read.
- **Verdict.** Guarantee (domain), redundant-with-parity (schema copies), explicit non-guarantee (consistency, replica
  count).

### b. Deny-list, deactivation and removal (ADR-0013, ADR-0030; ADR-0012, ADR-0031, ADR-0059 D4/D6)

- **Guarantee.**
  - A deactivation persists. Only an explicit user act changes a deny-list (ADR-0013 D3). The exception is a preset
    applied with `force`, which clears matching deny entries (ADR-0059 D6).
  - A required or locked artifact is never subtracted. ADR-0059 R6 qualifies this: an active override can satisfy the
    requirement.
  - Removal is pack-wide and deactivation is per project (ADR-0030 D1). Only `locked` is fully protected (D3).
- **Authoritative enforcement: two points with distinct failure modes.**
  1. **Write time.** `DocumentRules`: a create judges every deny entry; other writes judge only the entries they add;
     an entry on a required or locked artifact is refused `409 artifact_required` or `artifact_locked`.
  2. **Read time.** A stored deny entry on an artifact that a later pack upgrade made required is "tolerated, not
     applied" (ADR-0059 D4), and is listed in `denyNotApplied`.

  Point 2 is the real guarantee, because packs change after the write. Point 1 gives early feedback and keeps documents
  clean. This is **defence in depth, not redundancy**.
- **Overlap.** The scenario `activation-deny-satisfied.feature` and others; DIV-204; the closed refusal codes.
- **ADR-0030 removal.** D7 says "Representation is a candidate only": the shape of a removal entry and a role lock is
  still undecided after the 2026-11-14 amendment.
  - The DELETE endpoints (`ArtifactRemovalService`, `PackRemovalController`) remove a pack's *own* artifacts (ADR-0065,
    ADR-0081). They do not implement a derived pack's removal of an upstream artifact.
  - The `governance_policy_violation` code is now `raised: true` in `x-refusal`, but the `RefusalCode` javadoc still
    says "No load or query raises it yet". That is javadoc drift.
  - So the derived-removal guarantee is **declared, not enforced**. That is legitimate for a decision of concept, but
    it should not be counted as an assurance.
- **Removal consequence.** Without read-time precedence, a pack upgrade that makes an artifact required would be
  silently overridden by an old deny entry. Without the write refusal, users would store deny entries that never apply,
  with only `denyNotApplied` to tell them.
- **Verdict.** Guarantee, with defence in depth. The removal half is decided but unenforced.

### c. Refusal semantics (refusal codes, ADR-0056, RefusalHandler, registry and tests)

- **Guarantee.** Every non-2xx answer carries one of the 74 contract codes. Each code has one status and may override
  it per `operationId`. `retryable` and `raised` stay per code (ADR-0056).
- **Authoritative points.** There are two hand-maintained copies:
  1. The contract: `contracts/charter/schemas/CharterRefusalCode.yaml` (1,234 lines). It has 74 codes, 71 `raised`,
     and 17 with `operations` overrides.
  2. The service:
     - `RefusalCode` (kernel enum, 74 constants);
     - `RefusalHandler.StatusByCode` (status families);
     - `STATUS_BY_OPERATION` (built from three hand lists: `registrationStatusCodes`, `IMPACT_CHECKED_WRITES` and
       `ACTIVATION_WRITES`).

  The service does **not** read its statuses from the contract. ADR-0056 says "The service reads its status table for
  the override from the same map". The code says instead that the map is "held to" the contract by the scenarios. That
  is a documentation/decision drift.
- **Overlapping protections.** All of these are proxies of parity, with different coverage:
  - `RefusalHandlerTest.everyCodeHasAMapping` checks that a status exists, not that it is correct. Its own javadoc says
    it "replaced the compiler" after the exhaustive switch was removed.
  - `ReadConsistencySteps` `@After` checks that every refusal a scenario actually provoked has the status the contract
    declares (per operation) and is `raised: true`. Coverage-dependent: an unprovoked code or operation pair is never
    compared.
  - `ExampleCoverageTest.everyRaisedRefusalCodeIsProducedByAScenarioOrAnExamplePack` closes most of that gap for codes,
    not for code-by-operation pairs.
  - `ReservedRefusalCodesTest` (ArchUnit) holds the `raised` flag to whether any main class names the constant. It pins
    `RefusalHandler$StatusByCode` and the method names `statusOf` and `title` by name, which is incidental structure
    (see section 5).
  - `RefusalExamplesTest` (contracts) checks that examples name only raised codes.
  - The `switch-gate.yaml` register requires a scenario to assert every declared status of a "ready" operation.
  - Duplication inside the service: the not-found list exists twice and differs (`RefusalCode.java:297-314` has 17
    codes, `RefusalHandler.java:371-389` has 18; assessment L2 F10, LOW).
- **Why it was added.**
  - #293 (raised flags): the contract and the test could drift.
  - ADR-0056, operator ruling while landing PR #365: a 422 versus 500 split without minting new codes.
  - #639, OD-4 and R-REL rulings: more per-operation overrides. The ADR still says "Only `putPackRelationship` declares
    one", so its text was overtaken without amendment (ADR-0056 status is plain "Accepted").
- **Removal consequence.**
  - Without the `@After` parity, a status drift between the code and the contract would reach core's generated client.
  - Without `ReservedRefusalCodesTest`, the contract could advertise codes that the service never raises.
  - Change coupling `CharterRefusalCode.yaml` ↔ `RefusalCode` ↔ `ReservedRefusalCodesTest` is 28–41% (assessment). That
    is the price of the duplication.
- **Verdict.** Duplication (contract versus hand tables) compensated by parity proxies. The guarantee is only as wide as
  scenario coverage. **Inference:** generating `STATUS_BY_OPERATION` and the status families from `x-refusal` at build
  time would turn the proxy into a guarantee and retire one test family. This is not a recommendation to file; it is
  the counterfactual.

### d. Conformance corpus, divergence register, scenarios, round trip, example packs

- **ADR-0016 corpus harness over core's CLI.**
  - Decided on 2026-10-19 as "the conformance corpus alone gates the switch-over" (ADR-0010 D5).
  - Never built: no harness exists. A repository-wide `corpus` grep finds only `pep440_corpus.py`, `path_corpus.py` and
    `ProfileCorpusTest`.
  - Demoted by ADR-0055 D3 and ADR-0059 D1 (2026-11-03/04): "the design is the acceptance oracle, not core's Python
    answers".
  - Issue #72 (conformance as a blocking gate) was re-scoped to the switch gate and closed on 2026-11-12. #9 was
    re-scoped. #115 (pack-doctor parity) was closed `not_planned`. #14 (read shadow) is still open as a diagnostic.
  - ADR-0016's status line is still "Accepted, with Amendment 2026-10-19". The demotion is only in a body amendment of
    2026-11-03.
  - **`docs/conformance/README.md` (updated 2026-10-19) still says "The service must give the same answer as core's
    Python charter for the same input".** That contradicts the charter (judge against own model) and ADR-0059 D1. The
    freshness check cannot see it: the page is draft and inside 90 days, and the date check is a proxy. This is a
    living-documentation failure that no check catches.
- **Divergence register.**
  - `docs/conformance/divergences.yaml` has 118 entries, plus the `divergence-register.md` page.
  - Its header still names its consumers as "the conformance gate (#72) and the pack doctor parity test (#115)". Both
    are gone, and ADR-0059 D1 says "The register informs; it does not gate".
  - `DivergenceRegisterTest` checks only that its two forms agree (ids on both, none listed twice). That is
    **self-referential duplication**: two forms of one fact, kept equal by a test, with no consumer of the content
    except humans and core at switch time.
  - `scripts/packs/core_verdicts.py` (manual, "never gating") and `PlantedFilesTest` still use it to label planted
    divergences.
  - **Verdict:** informational record, burden roughly 118 entries × 2 forms. Its value lies in telling core what changes
    at the switch, which is legitimate. Calling it "enforced" is not.
- **Contract scenarios and the switch gate.**
  - 1,044 scenarios in 94 `.feature` files (the assessment counted 1,001 on 11-20, against 653 on 11-12).
  - Each `@contract` exchange is checked against schema, links and fingerprint.
  - `SwitchGate` fails unless every declared numeric status of a `ready` operation is asserted by some scenario, and
    unless each `held` entry names exactly its gaps (`switch-gate.yaml`, 104 lines).
  - This is a **guarantee of declared-status coverage**, and a **proxy for behavioural fidelity**: a status asserted
    once can still be wrong for other inputs.
  - Counter-evidence: the ADR-0059 D1 gate is enforced by an `@AfterAll` hook with controls (assessment strength), and
    ADR-0059 states plainly that "Ready is necessary for a switch, not sufficient".
- **Whole-pack round trip (ADR-0036, ADR-0070, ADR-0075 D8).**
  - Every file of charter's own example packs (`service/packs/src/testFixtures`) is read into the domain, written back,
    re-read and compared by meaning.
  - `wholePackRoundTrip` is a separate Test task (`excludeTags("whole-pack")` from `test`), "not part of check". It is
    required only through `CI gate / gate` via `whole-pack.yml`.
  - Defence in depth: ten per-kind round-trip tests run in `check` (`DomainRoundTripTest`, `PackRoundTripTest`,
    `PresetRoundTripTest` and others).
  - Its compensation machinery (`known-failures.yaml`, `expected-red.yaml`, `exclusions.yaml`) is entirely empty. It
    existed for upstream open-packs faults before ADR-0070 moved the gate onto charter-owned packs (#509, #604).
  - **Drift:**
    - `charter.md` ("verifyAll … and the whole-pack round trip"), the `quality-gates-style-guide`,
      `how-we-apply-directive-030` and the `verifyAll` description all say the round trip is part of `verifyAll`. The
      whole-pack gate is not.
    - `how-we-apply-project-002` says it "runs on every build and is never skipped". It is path-filtered and skipped on
      docs-only PRs, legitimately.
    - **Classification of this drift:** misstatement in the doctrine, not a hole in enforcement.
- **Verdict.** The corpus is an abandoned guarantee whose docs were not fully retired. The register is informational
  duplication. The scenarios and switch gate are a coverage guarantee and a fidelity proxy. The round trip is a
  guarantee, with redundant layers that are cheap and defensible.

### e. Service-authority seam with core (charter.offering.api; ADR-0010, 0011, 0018, 0021, 0033, 0084)

- **Guarantee claimed.** Core switches each operation independently, fail-closed, through a routing proxy over a
  client generated from the released contract (ADR-0021 D1–D5; ADR-0011 D1 "Fail closed, always").
- **Authoritative enforcement.** It is split.
  - **Here:**
    - the released contract bundles (`contract-release.yml`, `service-release.yml`; every service release bundles
      released contracts byte for byte, #650);
    - the oasdiff breaking-change check against the last released tag (`contracts/build.gradle.kts`, with its own
      `breaking-*` and `compatible-*` control cases);
    - `switch-gate.yaml`;
    - `client-java` (a generated client used in tests).
  - **In core:** the routing proxy, the daemon and fail-closed behaviour. None of it can be verified from this
    repository, and core is "not a consumer" until incorporation (charter.md).
- **Overlap.** The ADR-0022 versioning rule (0.x may break with `### Breaking`), `contracts/charter/CHANGELOG.md`, and
  the switch-gate register being itself "a breaking change of the contract" when moved.
- **Why it was added.** ADR-0008 (rewrite and replace) and the need to cut over per operation. ADR-0010 D5 originally
  made the corpus the gate. ADR-0059 replaced that.
- **Removal consequence.** Without the oasdiff check, PROJECT_002 failure (2) has no build-time guard. Without
  `switch-gate.yaml`, core would have no per-operation readiness signal.
- **Burden.** ADR-0018 has 6 amendments; ADR-0011 is superseded in part by three ADRs. The seam's own ADRs mostly
  describe core's side, which this repository cannot enforce.
- **Verdict.** Guarantee for contract compatibility; proxy for switch readiness. The runtime seam guarantees are
  out of scope here: ADRs about core's behaviour are design records, not assurances.

### f. Build and CI gates

| Gate | Guarantee / what it really checks | Enforcement | Why added | Removal consequence | Burden | Verdict |
|---|---|---|---|---|---|---|
| `verifyAll` | Every module's `check` plus build-logic `check`; contract validation and generation, unit tests, ArchUnit, scenarios, style | Root `build.gradle.kts`; run by `service.yml` under the gate | Charter gate (DIRECTIVE_030) | No single local definition of "green" | 13m18s warm (assessment F10); `validateContract` ~2m10s twice | Guarantee (aggregation) |
| `CI gate / gate` (ADR-0023, 0047) | The only required check; fails closed on detection failure, pause label and stale label events | `ci.yml` | GitHub cannot require path-filtered workflows | PRs with untriggered checks would block or pass silently | Regexes duplicate each workflow's `paths:`; a SIGPIPE bug (#579) made the gate **skip** groups silently until fixed; `scripts/ci/test_change_detectors.py` now guards it | Guarantee; path duplication = compensation |
| ArchUnit (ADR-0006) | Onion, purity, ports in domain, slice isolation, transport in adapter, network ownership | `HexagonalArchitectureTest` + 8 smaller rule files | ADR-0006 D5: "a build gate, not a habit" | Layering decays silently | 2,622-line test, 99 tests and 156 control references | Guarantee; suffix rule = proxy; FQN pins = incidental; no cycle rule (gap) |
| Spotless / Checkstyle / Error Prone / NullAway / doclint | Format; CCN ≤ 15, NPath ≤ 1000, ≤ 60 lines per method, nested-if ≤ 1; null contracts; Javadoc validity | `charter.hand-written` in `check` | Build-retro mission; ADR-0058 (complexity, no grandfathering, #367) | Style drift; NPEs | Little runtime cost; refactors to meet limits | Format and null: guarantee. Complexity: proxy; method-level gate coincides with class growth (9,462 lines in 7 classes > 1,000 lines, no `FileLength` module) |
| Exception register `suppressions.xml` | "One register of exceptions … never relaxed in source" | `CheckstyleRegister.kt` checks **only its own bookkeeping** (fields, sunset, Size) | NFR-001, ADR-0058 | — | Small | **Proxy reading cleaner than reality.** Size 0, but main has 6 inline `@SuppressWarnings`, two of them Error Prone `UnusedMethod` on Jackson mix-ins (`ProfileJson.java:75,97`, legitimate). One suppresses a Checkstyle check that is not configured (`PackDescriptorDso.java:81`). The `how-we-apply-030` failure mode "suppressing inline instead of in the register" is violated, and nothing detects it |
| `check_docs.py` (8 checks) | frontmatter, related, links, orphans, adr numbering, changelog naming: structural integrity of the docsite; `terms`: forbidden and alias terms | `docs-cleanliness.yml` (gating) | ADR-0003, ADR-0047 | Broken site, vocabulary drift | 809-line script, terminology file, wordlist | Structural checks: guarantee. `terms`: guarantee (deliberately ossifies wording for ubiquitous language). `freshness`: **proxy** (draft 90 d, active 180 d, ADR 365 d); the repository is about 8 weeks old, so it has never been able to fire, and it misses content staleness (`docs/conformance/README.md`) |
| markdownlint-cli2 | Markdown style | `continue-on-error: true` (ADR-0023) | — | — | — | **Advisory.** The charter's "Gates before merge" lists it as a gate (doctrine drift). PR #683 records 7 MD038 errors on main |
| cspell | Spelling | Gating | — | Typos | Wordlist upkeep (e.g. ULIDs, 56b7641d7) | Proxy for prose quality; cheap |
| lychee | External links | `docs-nightly.yml`, schedule only | — | — | — | Report-only proxy |
| Whole-pack gate | See d | `whole-pack.yml` via gate | Epic #186, operator 2026-11-05 | See d | Separate job | Guarantee |
| Mutation floor (ADR-0062) | `detected×100 ≥ floor×mutants` per group, weekly | `mutation-testing.yml` (cron Mon 02:43), alert issue on red | #239; test-strength backstop | Large test deletions unnoticed | Runs of 1h21m; the packs-storage shard alone 84 min (#687); floors kept in Kotlin and Python (50% change coupling); `routing` and `routing-edge` floors set without measurement (assessment) | **Proxy** (ADR-0062: "does not catch a single weakened test") and **compensation** for no per-PR PIT. Governance: charter paragraph + `how-we-apply-no-full-heavy-suites` + `MutationIsolation` (build fails if `verifyAll`/`check` reach PIT) + `MutationWorkflowGuardTest`. The build guard already makes the *gate* PIT-free. The prose rule governs agent behaviour (running `:packs:pitest` directly), which nothing enforces |
| SonarCloud (ADR-0058) | Security and reliability ratings | `sonar.yml` nightly, `continue-on-error` | Operator, ADR-0058 | Little; overlaps Error Prone and Checkstyle | Nightly `verifyAll` and scan | Proxy, mostly redundant. "Quality Gate has FAILED" every night with no named condition; `pack-check` missing from sources (assessment L4 F2/F3); #463 open |
| CPU-time budgets (ADR-0057) | Timing budgets per test | `timing-nightly.yml`, report-only, "pull-only: … nobody is notified" | Runner variance about 2× | None on correctness: correctness checks stay in `:packs:test` (deliberate de-duplication) | Nightly 20-minute job | Proxy. Dead 2026-11-19/20 with no one told (assessment HIGH); #644 now fails when a budget class leaves no result |
| Dependency verification | SHA-256 of every Maven artifact and its metadata | `gradle/verification-metadata.xml`, strict by default | PROJECT_002 "no unverified dependency", DIRECTIVE_051 | Supply-chain exposure | 593 components; 19 commits regenerating it | Guarantee for Maven (trust on first use). Not covered: the wrapper distribution (no `distributionSha256Sum`), signatures off, `npx --yes cspell@ver` and markdownlint. GitHub Actions are SHA-pinned (good). The JDK setup script verifies a checksum from the same API as the download (its own comment concedes this guards transfer, not source) |

## 3. CS1: governance-to-behaviour matrix

Severity column legend:

- **NN:** non-negotiable (PROJECT_002, "no exception granted");
- **Gate:** CI blocks;
- **Must:** obligatory in prose, no automated check;
- **Should:** desirable.

Discretion column: who may accept a deviation, according to the doctrine.

| Expectation (source) | Purpose | Prescribed conduct | Proxy (observable of compliance) | Actual enforcement | Severity | Discretion: who may accept a deviation | Evidence required to progress | Change over time |
|---|---|---|---|---|---|---|---|---|
| PROJECT_002 (1): no divergence from the charter's model | Correct governance answers | Scenarios from own model; a divergence is an operator ruling | Scenarios green; divergence register entry with ruling | `@contract` scenarios + switch gate (CI); the register does not gate | NN | Operator ruling only (tactic: "recorded as an operator ruling") | Green gate; ruling id in register | 10-27: round trip = meaning (ADR-0036). 10-29: judged against own model, not core (epic #186) |
| PROJECT_002 (2): contract honoured, versioning rules kept | Consumers can rely on the contract | CHANGELOG line, `### Breaking` on 0.x minor | oasdiff result; CHANGELOG diff | oasdiff check in `verifyAll`; release gate | NN | None ("no exception for the first two") | Green check, CHANGELOG entry | Stable since 10-18 |
| PROJECT_002: round trip by meaning; no unverified dependency | Lossless pack I/O; supply chain | Never skip the round trip; strict SHA-256 | Whole-pack job green; `verification-metadata.xml` diff | Gate (path-filtered); Gradle strict verification | NN | None stated. Known-failure list is "self-expiring", keyed to an issue | Green job | 11-05 gate before merge; 11-11 moved to own example packs (ADR-0070) |
| PROJECT_002 tactic: "Bound any other exception" | Make exceptions visible | Scope, reason, approver, sunset in PR and `open-questions.md` | Fields present in PR body | Nothing | Must | **"approver"** named but not designated | The four fields | Since 10-18 |
| PROJECT_001: Mission vs Op; land by PR | Traceable intake | Non-trivial → mission; small → Op | Branch and PR exist; mission dir in `kitty-specs/` | Branch protection (PR + gate); mission/Op choice not checked | Must | Operator (classification is the actor's own) | PR | Stable |
| PROJECT_001: squad at plan point and before merge, then operator approval, for contract, architecture and domain changes | Catch costly misses | Run a squad twice, record dispositions, operator approves | "Independent adversarial review (agent)" comment; findings with dispositions | Review only; nothing checks it. `pr_approvals: 1` not verified | Must | Operator approves; **the open-packs procedure says the squad is "Optional … never a mission gate"** and lists "Hard-wiring the squad as a gate" as an anti-pattern | Comment + approval | 11-25: reviews move into the runner session (no reviewer sessions); "folds every finding" |
| Fold rule (charter, `issue-tracker.md` Rule 1, `AGENTS.md`) | Stop deferred minors becoming big problems | A squad finding below MEDIUM is folded before merge, also when it predates the change; otherwise "Not done" with a concrete reason; never filed | "Not done" section; no `follow-up` issue for a minor | Nothing automated; review only | Must (obligatory since 11-22) | Not stated. Rule 1 enumerates *reasons* (wrong for this change, needs an operator decision, collides with work in progress) but no *authority*. In practice agent reviewers accept: "the Tier R reviewer accepted it as recorded" (#656); "not folded here, per the Tier R review" (#647) | Concrete reason in PR body | 11-11: fold / record / **drop** (cosmetic). 11-22: drop removed, fold made the default "when we can"; text says "is folded … before it merges". 11-25: "folds every finding" (orchestration) |
| Close delivered issues (Rule 2) | Small tracker | `Closes #N`; close with evidence; tick epic | `Closes` keywords; epic checkbox | GitHub auto-close on keyword; rest manual | Must | — | Evidence comment | 11-11 |
| Follow-up expiry 21 days (Rule 3) | Bound the backlog | Triage closes unmilestoned, unassigned follow-ups | Label age | **Manual triage only** (no workflow found) | Must | Operator (by milestoning) | — | 11-11. Snapshot: #530 and #531 are past 21 days and still open, but the charter itself names them as the PIT tuning exception, a rule conflict |
| Rule 7: one place per fact | Clean metadata | Native type; one priority; milestone on every open issue | Label and milestone fields | Nothing | Should/Must | — | — | Snapshot: 0 legacy kind labels, all open issues have one priority, **10 open issues lack a milestone** |
| Canonical model; no legacy reader (charter, `AGENTS.md`) | One shape, no compatibility debt | Replace old shape outright | Absence of old-shape readers | Review only | Must | Operator ruling (assessment: "none has a ruling" for the remaining readers) | — | 11-10. Activation v1 reader and `DoctrineGraph` names (25 main lines) remain: ambiguity on persisted state |
| Tests and examples carry only the canonical shape | No legacy in fixtures | Old shape only in error-handling tests; never exempt from parity | Fixture scan | Partly: round-trip and example-pack gates fail on non-canonical content; exemptions visible in empty baselines | Must | None | — | 11-10 |
| DIRECTIVE_025 boy scout | Leave touched areas better | Fix failures in touched files, or defer with a reason; fold domain debt; file out-of-domain defects | Lint and test clean in touched files | `verifyAll` keeps touched code clean; reasons manual | Must ("default stance") | Actor, with "explicit rationale" | Reason in PR | 11-22: tidy-ups outside the domain are not filed |
| DIRECTIVE_030 quality gate | Catch regressions before handoff | `verifyAll` on Java 25; docs checks on docs changes | Gate green | CI gate | Gate | None for the gate | Green gate | 11-20: PIT removed from all mission work |
| DIRECTIVE_034 test-first | Tests define the contract | Failing scenario or test first, "show it failing" | Red-then-green evidence; commit order | **Nothing.** Of commits touching a `.feature`, 157 also touch main Java in the same commit and 91 do not; red is unobservable for the 157 | Must | — | "Show it failing" (often absent) | Stable |
| DIRECTIVE_037 living documentation | No stale picture | Docs, scenarios, CHANGELOG, ADRs in the same PR | Same-PR doc diffs; `check_docs` green | `check_docs` structural + freshness (date proxy) | Must | — | — | Stable. Misses: `docs/conformance/README.md`, the `RefusalCode` javadoc, ADR-0056 text, the review-policy tactic |
| DIRECTIVE_041 tests as scaffold | Tests fail exactly when the contract breaks | Outcome assertions; every gate with a planted violation | Known-bad controls | ArchUnit controls present (156 references); mutation floor weekly | Must | — | — | Stable. Tension: 121 `hasMessage(` + 367 `hasMessageContaining(` assertions pin wording |
| QA_003 no fake green | Reports as green as the run, no greener | "Tests run" section with counts; never skip to green | Counts in PR | The gate fails closed (pause label, detection failure); PR sections manual | Must | — | Counts | Snapshot: 45 of 66 code PRs since 11-11 have a tests section, 36 have counts. Real incidents: #579 (gate skipped silently), timing nightly cancelled silently (assessment HIGH) |
| NO_FULL_HEAVY_SUITES_IN_MISSION and no PIT in mission | Save CI and agent time | Targeted runs; PIT only weekly or dispatched; no mutation numbers in briefs | Commands recorded in PR | `MutationIsolation` for the gates; prose for agents | Must (two named exceptions) | **Operator only**, with exactly two exceptions named (new module first floor; PIT tuning #530/#531) | — | 11-20: four commits in one day refined the exceptions |
| Gates before merge: markdownlint | Markdown style | "Gates before merge" | Lint green | **Advisory** (ADR-0023 `continue-on-error`) | Charter says Gate; reality Should | — | — | Contradiction since 11-01 |
| Commit trailer, no model name (charter, `AGENTS.md`) | Attribution policy | `Co-Authored-By: Claude <noreply@anthropic.com>` | Trailer text | Nothing in CI | Must | — | — | 11-25 replaced "no trailer". Since 11-26: 85 of 88 commits have the canonical trailer, 4 name a model, 3 have none. The session harness injects a model-named trailer, which conflicts with the rule |
| Cloud sessions: tooling in the setup script; siblings read-only; draft issues `open-packs#TBD-*`; no reviewer sessions | Reliable parallel runs | As listed | PR hand-offs list drafts | Nothing | Must | Orchestrator files drafts | — | 10-27/28 lessons; 11-25 ruling |
| `AGENTS.md` "ALWAYS run `spec-kitty dispatch`" for "hey spec kitty" | Governed Ops | Dispatch before answering | Op id in PR | Nothing | Must | — | Op id | rc8 orientation block |
| Code style (`code-style-and-conventions.md`) | Consistent construction | Records, builders, typed ids, `@NullMarked`, named exceptions, ArchUnit controls | Code shape | Partly: Spotless, NullAway, ArchUnit (domain annotations), Error Prone; builders and typed ids by review | Must (gated parts) / Should | — | — | 10-21 |

## 4. Does the doctrine separate desirable from obligatory, and severity from remediation?

### 4.1 Desirable versus obligatory

- **Mostly obligatory, little graded language.** The charter and `AGENTS.md` speak in obligations ("is folded", "never",
  "no exception"). The underlying directives grade themselves:
  - DIRECTIVE_025 is a "default stance … defer only with an explicit rationale";
  - RECONCILE_CHANGE_SCOPE_TENSIONS says the tension "is real and intentionally left unresolved";
  - the adversarial-squad procedure is "Optional and charter- or memory-activated — it enriches the flow, it does not
    gate it".

  The charter converts several of these defaults into musts without saying it overrides them. For PIT it does say so
  explicitly ("This overrides the open-packs testing doctrine"). It does not do the same for squad optionality.
- **The 2026-11-22 rule is the clearest example of desirable hardened into obligatory.**
  - The operator's words (commit `24121492d`, quoted in all three files): "deferred nits and minors tend to cause big
    problems later on; **address them when we can**".
  - Transcription:
    - the charter: "A squad finding below MEDIUM **is folded** into the pull request **before it merges**, also when it
      predates the change";
    - `AGENTS.md`: "Fold … before the merge";
    - Rule 1: "Fold it … before it merges".
  - The "when we can" survives only as the escape clause, narrowed to three enumerated reasons.
  - The 2026-11-25 orchestration rule goes further: the runner "folds **every** finding" (charter, `AGENTS.md`,
    `cloud-session-setup.md`). That has no severity qualifier and no "Not done" alternative.
  - Three readings now coexist:
    1. "when we can" (desirable);
    2. "fold unless one of three reasons" (obligatory with bounded exceptions);
    3. "fold every finding" (absolute).

  This is **ambiguity in the rule**, not misinterpretation by actors.
- **Stale contrary text.** The generated `review-policy-tactic` still prescribes dispositions "accepted, deferred,
  **dropped**, overruled". The open-packs procedure forbids dropping ("never dropped"), and the 11-22 amendment removed
  "drop". It is a living-documentation miss in the doctrine itself.

### 4.2 Severity versus remediation

- **The severity scale is not defined in the governance.**
  - "MEDIUM" is the pivot of Rule 1, but no charter, `AGENTS.md` or `issue-tracker.md` text defines LOW, MEDIUM or HIGH.
  - The squad procedure asks for `[SEVERITY]` with no scale.
  - The QA glossary has a defect severity scale (critical, high, medium, low, "on technical impact alone").
  - The 2026-11-20 assessment defines its own scale ("HIGH is a risk to correctness or to a gate's ability to see a
    regression; MEDIUM is a cost on every change to a hotspot").

  Severity is therefore assigned by each reviewer subagent ad hoc. Agents also use a "Tier R" label that is undefined in
  governance (PRs #626–#656; ADR-0083 cites "Tier R review B2/B3/N3").
- **Severity and remediation are coupled for below-MEDIUM and decoupled above it.**
  - Below MEDIUM, the remediation is uniform: fold. Severity no longer informs *whether* to fix, only that it is not
    filed.
  - At MEDIUM or above, the doctrine prescribes **no remediation at all**. Rule 1's filing criterion is orthogonal to
    severity: "a correctness, data or security risk, or when the operator asks".
  - So a MEDIUM maintainability finding has no rule: neither fold nor file.
  - **Inference:** this inverts the usual gradient. The cheapest findings carry the strictest obligation, and the costly
    non-risk findings carry none.
- **Remediation is also coupled to *where* the finding lies, which the rule does not reconcile.**
  - "also when it predates the change" invites scope growth.
  - The semi-auto procedure classes "widening scope beyond the agreed issue-set" as an escalation-class decision.
  - DIRECTIVE_025 folds only domain-matched debt.
  - Actors resolve this by narrating it: "It is not local, so it is not folded" (#647); "predates this change … Filed as
    a follow-up under issue rule 1" (#678, a correctness gap). These are reasonable interpretations, not violations. But
    "not local" is not one of Rule 1's three reasons.

### 4.3 Who may accept a deviation

- **Designated:**
  - the operator, for PROJECT_002 rulings, the PIT exceptions, follow-up scheduling and discrepancy responses
    (ADR-0084 D3);
  - and "an approver" (PROJECT_002 tactic), who is not named.
- **Undesignated:** the fold rule, boy-scout deferrals, the squad dispositions, test-first and living documentation.
  The actor records a reason, and nobody is named to judge it.
- **Practice:** agent reviewers accept deviations.
  - #656: "the Tier R reviewer accepted it as recorded".
  - #653: "The reviewer marked it optional, not a finding". Reclassifying a finding as a non-finding sidesteps the fold
    rule.
  - The review-policy tactic gives the operator the ruling on "divergent findings" only.
- **Severity is fixed per rule only for PROJECT_002**, and there the doctrine is precise: non-negotiable, no exception,
  approver for others.

### 4.4 Ambiguity in the rule versus misinterpretation (separated)

| Case | Ambiguity in the rule | Misinterpretation by actors |
|---|---|---|
| Fold "when we can" / "before it merges" / "every finding" | Yes: three texts, three strengths | — |
| MEDIUM undefined | Yes | — |
| Squad obligatory (charter) versus optional (procedure) | Yes: no explicit override | — |
| "No legacy reader": pack shapes versus persisted activation state | Yes | — |
| `verifyAll` "includes" the whole-pack round trip | Doctrine misstatement (charter, styleguide, tactic, task description) | — |
| markdownlint as a gate | Doctrine contradicts ADR-0023 | — |
| Inline `@SuppressWarnings` against the "single register" rule | Partly: the register says Error Prone exceptions are recorded as comment entries; nobody did | Yes: 6 inline suppressions, register "Size: 0" |
| `docs/conformance/README.md` still core-as-oracle | — | Living-documentation miss (DIRECTIVE_037) |
| Model-named trailers (4 commits) | — | Yes, under a harness instruction that conflicts |
| #530/#531 past 21 days | Rule conflict: the charter names them as an exception | — |
| "not local, so not folded" (#647) | Rule gives no scope criterion | Reasonable interpretation |

## 5. Ossification: do ADRs and tests fix incidental structure?

**Sample.** A systematic sample of every sixth ADR from 0001: 0001, 0007, 0013, 0019, 0025, 0031, 0037, 0043, 0049,
0055, 0061, 0067, 0073, 0079 and 0085 (n = 15). The judgement is on the *Decision* section.

- **Essential:** a consumer-visible contract, a domain semantic, a policy or a hard constraint.
- **Incidental:** internal class names, package placement, operational tunables or wording that could change without
  changing behaviour.

| ADR | Decides | Class | Rationale |
|---|---|---|---|
| 0001 | Java service, OpenAPI contract first, Python stays as seam | E | Strategy |
| 0007 | REST + HATEOAS sole contract of record; GraphQL later; MCP deferred | E | Public surface (cites DM ids, not names) |
| 0013 | Activation ledger, deny-list semantics, required never subtracted, work split | E | Domain semantics (D1/D6 since superseded; 11 amendment lines) |
| 0019 | `/packs` resource model, URL map, `Links` component | M | URL map is contract (E); component naming is incidental |
| 0025 | `Relationship` VO in `kernel.domain`, `RelationType` enum, `DrgEdge` demoted to a DSO in `packs.infra.storage` | I | Mostly class names and packages; essential kernel: "component owns its relationships, traversal lazy" |
| 0031 | Requirement authored as a preset | E | Domain; explicitly leaves representation open (counter-evidence: deliberate restraint) |
| 0037 | `Pack` keyed by `ArtifactKind`, `KindBinding`, `SerializationStrategy`, `WholePackStore` | I | Internal design patterns fixed by type name (455 lines) |
| 0043 | Sanitized shape rules; procedure shape; toolguide guide; guide fetch security (HTTPS 443, allowlist, global unicast, 10 s deadline) | M | Pack format and security are essential; numeric tunables incidental (configurable) |
| 0049 | Glossary contexts and terms; URN `term:<ctx>/<id>`; reads; layout "(proposed)" | E | Public format and URLs |
| 0055 | Service first, resolver before layer merge, design as oracle | E | Sequencing policy |
| 0061 | One replica per deployment | E | Operating constraint |
| 0067 | Principle `{name, description}`, ordered, unique, no cap | E | Pack schema |
| 0073 | 12 decisions: excluded files, `README.md` as the pack document, JSON default, strong ETag + `Vary`, refusal code, aside copy during swap | M | Contract behaviour (E) interleaved with per-finding rulings ("call 4", "squad A4") |
| 0079 | Maven mirror order; retry 5× at 2/4/8/16 s; native build 60 min | I | Build tunables at ADR level (decision 5, verification unchanged, is essential) |
| 0085 | Pack update applies at once unless pinned | E | Policy |

**Count:** 9 essential (0001, 0007, 0013, 0031, 0049, 0055, 0061, 0067, 0085), 3 mixed (0019, 0043, 0073), and 3
incidental-leaning (0025, 0037, 0079). So about 20% of the sample decides mainly incidental matters, and about 40%
carries some incidental content.

Corpus-wide indicators:

- 29 of 85 ADRs name 5 or more distinct CamelCase type names, and 9 name 15 or more.
- 17 ADRs name concrete package paths.
- The ADRs total 21,372 lines.
- 28 of 85 have a plain "Accepted" status. The rest carry in-place amendment chains, some over 600 characters (ADR-0075:
  ten amendments and notes in its status line).

**Tests that enforce incidental structure:**

- `ReservedRefusalCodesTest` pins `RefusalHandler$StatusByCode`, a synthetic `RefusalHandler$1`, the method names
  `statusOf` and `title`, and `PlacementCodes` by name. Its own javadoc records that the status table was moved into a
  nested class "as a mapping" so that this guard leaves it out. The production structure was shaped to fit the test.
- `HexagonalArchitectureTest` pins FQNs such as `packs.infra.storage.FileSystemPackInspector`, `PACK_DOCTOR_MAIN` and
  `PACK_REMEDIATION`. It identifies ports by the `*Repository`/`*Gateway` suffix, so a naming convention stands in for a
  structural fact. It also hard-codes the package grammar `ai.speckitty.charter.<concern>.<layer>`, which ADR-0006 D4
  fixes. That one is defensible: the package grammar *is* the layering mechanism.
- Wording: 121 `hasMessage(` and 367 `hasMessageContaining(` assertions. Scenario text such as "the detail names the
  parameter …" (#411). In main code, fault identity is decided by matching message text (assessment L2 F1:
  `AssemblyRules.java:171-293`, `endsWith` and a split at `": "`). Wording is load-bearing in both production and tests,
  so rewording a message is a behaviour change. **Inference:** this ossification is accidental, not designed. The
  `terms` docs check, by contrast, deliberately fixes vocabulary.
- `KindBindingsTest` `hasSize(15)` (assessment LOW, friction).

**Counter-evidence (legitimate ossification):**

- Contract-visible names (refusal tokens "never change once released", operationIds, URNs, schema fields) must be
  fixed. ADRs that fix them are essential.
- ADR-0006's rule names and package grammar make ArchUnit possible.
- Several ADRs deliberately decline to fix representation: 0030 D7, 0031 D6, 0084 D7 and 0085 D7 ("Representation is
  unchanged").
- The amendment-in-place practice (ADR-0084 D6: "The original text stays unchanged") preserves history at a cost to
  readability. It does not freeze code.

**Ossification by obsolescence (inference).** Detailed ADRs go stale rather than freeze:

- ADR-0056 says "Only `putPackRelationship` declares one" override; 17 codes now have them, with no amendment.
- ADR-0016's status line still reads "Accepted".
- ADR-0010 D5 ("the corpus alone gates") survives under a status note.

Readers who trust the decision text get a wrong picture. That cost belongs with DIRECTIVE_037 rather than with
ossification.

## 6. Synthesis

1. **The real guarantees sit in a few places, and they are well built:**
   - the domain rules (activation, deny-list read precedence);
   - contract compatibility (oasdiff);
   - the whole-pack round trip;
   - ArchUnit with known-bad controls;
   - the fail-closed `CI gate / gate`;
   - Maven SHA-256 verification.

   Their overlaps are mostly defence in depth with distinct failure modes: per-kind and whole-pack round trips;
   write-time and read-time deny checks.
2. **Duplication compensated by tests is the dominant pattern for refusal semantics:**
   - contract `x-refusal` versus hand tables, with parity only as wide as scenario coverage;
   - schema versus OpenAPI for `ActivationConfig`;
   - the two divergence-register forms;
   - the CI path regexes versus workflow `paths:`;
   - mutation floors in Kotlin and Python.

   Each costs change coupling and a guard test, and each was added after a drift incident (#293, #579) or by design.
3. **Several assurances are proxies whose blind spots have been demonstrated:**
   - the freshness date (cannot see `docs/conformance/README.md`);
   - method complexity (weight moved to classes);
   - the mutation floor (single weakened tests);
   - the register "Size: 0" (inline suppressions);
   - CPU budgets and Sonar, both silently dead or red for days.
4. **One mechanism was decided, never built and then demoted without its documents being retired:** the ADR-0016
   corpus, with `docs/conformance/README.md` and the divergence-register header still describing it.
5. **The doctrine is precise for the non-negotiables (PROJECT_002) and imprecise below them:**
   - severity is undefined;
   - three strengths of the fold rule coexist;
   - no remediation rule exists at MEDIUM or above for non-risk findings;
   - squad optionality contradicts the charter;
   - no authority is named for accepting a fold-rule deviation, and in practice agent reviewers accept them.

   Enforcement of governance conduct (as opposed to code) is almost entirely by review narrative in PR bodies. That
   narrative is extensive: 40 of 66 code PRs since 11-11 carry "Not done", and 45 carry a tests section. It is also
   self-graded.
