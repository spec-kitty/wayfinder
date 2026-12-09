---
title: "Operation Crime Scene: charter test-suite inventory (CS2)"
description: Working file of the charter stream - the test-suite inventory, the stratified sample and the mutation and refactor probes.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 32
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** A working file of the charter research stream: the test-suite inventory. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with a marked change.** The text below is the
> researcher's file `work/cs2-tests.md` (sha256 `d21652402206` before these changes). Only this note and the page metadata are added, and two sandbox
> paths are shortened to `scratchpad/scan.sh` and `scratchpad/probe.sh` (the
> full paths named a temporary session directory).
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.

# CS2: do the tests optimise for proxies? (spec-kitty-charter @ 174a07290)

Read-only forensic study. Nothing in `/home/user/spec-kitty-charter` was edited. All probes ran in
`/home/user/crime-scene-charter/work/cs2-copy` (`git clone --local`), and every mutation was reverted with
`git checkout -- .` after its run.

## 0. Verdict in one paragraph

Mostly **no**. The suite is overwhelmingly outcome-oriented. It has unusually strong anti-vacuity discipline:
197 of 741 test files carry explicit positive or failing controls, every ArchUnit rule has a planted
"bites" fixture, and only about 7 of 7,202 test methods assert nothing beyond `isNotNull`. Mockito
interaction checks are rare. History shows the project removing proxy-shaped tests on purpose: commit
1881eabbc retired prose pins and a reflection shape pin, commit ef7b396e7 retired duplicate tests, and the
operator banned PIT runs in mission work on 2026-11-20 (ADR-0062). Mutation probes on the kernel caught
4 of 5 behavioural mutants. The one survivor is masked upstream by a schema enum.

There is a real but **bounded** proxy-shaped minority, about 15 to 20 files, in three families:

- (a) **Retired-name and rename scans** over source and doc text. They prove that a refactor happened, and
  they recur across at least four independent missions (E5).
- (b) **Reflection structure pins.** One of these supplied the only "red" in a red-first commit for a
  refactor (E3). A behaviour-preserving probe confirmed it fails on a harmless change (E4).
- (c) **Prose and wording pins** spread across golden files, scenarios, unit tests and contract-description
  tests. They are a deliberate design choice, but they carry a recurring cost and redundant assurance.

None of these families was shown to conceal a defect. Their cost is friction, and in one case it was
obstructive: a scan test broke the mutation-report pipeline (E4).

## 1. Population

| Stratum | Files |
|---|---|
| `*Test.java` total | 741 (7,202 `@Test`/`@ParameterizedTest` methods, by parser) |
| service/packs | 403 |
| service/activations | 83 |
| service/deployable (incl. Cucumber glue, ArchUnit) | 74 |
| service/kernel | 35 (38 classes and 3,133 test executions at run time) |
| service/artifacts-edge | 31 |
| service/pack-validation | 20 |
| contracts/src (contract lint, compat gate) | 18 |
| service/profiles-edge / pack-doctor | 15 / 15 |
| others (web-transport, missions-edge, profiles, client-java, routing*, missions) | 47 |
| Gherkin `.feature` (contracts/charter/scenarios) | 94 files, 1,039 scenarios, 8,406 Then/And/But lines |
| build-logic Kotlin tests | 15 |
| Python tests (scripts/) | 4 test modules (+2 helpers) |
| ArchUnit-importing test classes | 9 (HexagonalArchitectureTest: 58 rules, 99 tests, 107 `assertBites` calls, 121 bad-fixture files) |
| Golden files | 4 (surfaces.json 81 KB / 16 rewrites, validate.json 52 KB / 8, composition.json 31 KB / 6, registration-before-wp12.json frozen) |

The prompt's "94 contracts/charter" figure is the feature-file count. There are 18 Java test files under
`contracts/src`.

## 2. Automated discovery (step 1)

Scope: `git ls-files '*Test.java'`. Columns give files that match and total lines that match.
Scripts: `scratchpad/scan.sh` and `dups.py`. The scratchpad may be cleared;
the regexes are reproduced here.

| Signal | Regex (`grep -E`) | Files | Lines | Reading |
|---|---|---|---|---|
| Reads files as text | `Files\.(readString\|readAllLines\|lines)\(` | 118 | 268 | Mostly pack fixtures and contract YAML (legitimate) |
| Reads `.java` source | `\.java"\|src/main/java` | 10 | 23 | **Source-text scans**: RetiredNamesScanTest, RetiredFieldNamesTest, RetiredMissionFieldNamesTest, NoPackCheckSurfaceTest, AgentProfileEntityTest, RelationSetParityTest, XSourceCitationsTest, ClientOutputTest, PackDoctorJarTest, AgentProfileYamlTest |
| Reads docs / repo prose | `"docs/\|Path\.of\("docs\|resolve\("docs\|README\.md\|CHANGELOG\|AGENTS\.md\|charter\.md\|\.kittify` | 55 | – | Mostly pack companions (README.md *inside packs*). True doc readers: EndpointTableAdrTest (parses ADR-0077's table), ChangelogFragmentsTest, release gate tests |
| ArchUnit | `com\.tngtech\.archunit` | 9 | 65 | Each rule has a planted violator (`assertBites`) |
| Reflection, declared members | `getDeclared(Method\|Field\|Constructor\|Classes)\|setAccessible\(` | 15 | 20 | Mixed: table parity (legitimate), shape pins (ArtifactKindTest:52-59, OneClosureFaultTypeTest:48-54) |
| Reflection, modifiers / records | `isSealed\(\)\|getPermittedSubclasses\|isRecord\(\)\|getRecordComponents\|Modifier\.is` | 14 | 21 | Same |
| `Class.forName` | `Class\.forName\(` | 4 | 4 | Enumerating generated models (legitimate) |
| `doesNotContain*` | `doesNotContain(Key\|Entry\|Pattern\|Subsequence\|Sequence)?\(` | 168 | 347 | Mostly output assertions. A minority are absence-of-old-name in source or prose |
| Absence wording | `[Nn]ever ?[Mm]entions\|no ?[Ll]onger\|[Nn]oLonger\|is ?[Gg]one\|[Rr]etired\|[Ll]egacy\|oldName\|[Ww]asRemoved\|[Rr]emoved` | 149 | 500 | Overwhelmingly behavioural ("a pack that is gone is stale_input") |
| Test names claiming a refactor | `(void\|@DisplayName\().*([Gg]one\|[Rr]emains\|[Ss]urvives\|…[Rr]etired\|[Ll]egacy\|[Dd]eleted\|[Rr]emoved…)` | 97 | 195 | By hand, about 6 are refactor proofs (below). The rest are runtime behaviour |
| Mockito import | `org\.mockito` | 32 | 75 | Stubbing |
| `verify(` | `\bverify\(` | 4 | 6 | Rare |
| `inOrder(` | `inOrder\(` | 1 | 4 | A local helper, not Mockito |
| `times(n)` | `\btimes\([0-9]` | 2 | 4 | ExampleVocabularyInForceTest:91, PacksVocabularyTest:102,119 (call-count pins) |
| `verifyNo(More)Interactions` | `verifyNo(More)?Interactions` | 7 | 23 | Mostly "reads nothing" guarantees |
| Golden / snapshot | `[Gg]olden\|[Ss]napshot\|[Aa]pproval\|\.expected\|expected[-_/]` | 91 | 792 | Mostly conformance `expected.json` cases. Four byte-for-byte golden files |
| `isNotNull();` | `isNotNull\(\);` | 96 | 143 | Usually a precondition. **Only 7 tests** assert nothing but `isNotNull` (parser) |
| `assertNotNull` / `assertTrue(true)` | as written | 0 | 0 | – |
| `assertDoesNotThrow` / `doesNotThrowAnyException` | same | 54 | 158 | Almost all wrap `ArchRule.check`, paired with bite tests |
| `size()>0` / bare `isNotEmpty();` | `size\(\) ?> ?0\|isNotEmpty\(\);` | 70 | 105 | Mostly non-vacuity preconditions |
| equals/hashCode tests | `hashCode\(\)\|EqualsVerifier\|…` | 4 | 7 | Negligible |
| Accessor-named tests | `void (get\|is\|set)[A-Z]\w*\(` | 28 | 41 | Read by hand: behaviour names (`isRefused…`), not getters |
| ADR number in test name | `(void\|@DisplayName\(").*(ADR\|[Aa]dr)[-_ ]?[0-9]{2,4}` | 45 | 55 | Traceability |
| ADR anywhere | `ADR-?[0-9]{3,4}` | 276 | 505 | Traceability in Javadoc |
| Issue refs | `#[0-9]{2,4}\b` | 346 | 904 | Traceability. 120 of 1,968 `@DisplayName`s carry `(#N` |
| squad / fold wording | `[Ss]quad\|\b[Ff]old(ed\|s)?\b` | 58 | 90 | Comments only. 2 hits in names, both about YAML "folded" blocks or case-folding |
| `@Disabled` | `@Disabled` | 0 | 0 | No skipped tests |
| `Thread.sleep` | `Thread\.sleep` | 2 | 2 | – |
| Exact exception message | `hasMessage\("` | 55 | 107 | Wording pins (family W) |
| Contained message | `hasMessageContaining\(` | 127 | 381 | Weaker wording pin |
| Exact `detail()` text | `detail\(\)\)\.isEqualTo\("` | 17 | 35 | Wording pins |
| `toString()` pinned | `toString\(\)\)\.isEqualTo\("` | 14 | 19 | Mostly value formatting (BigDecimal, URN) |
| Explicit controls | `[Cc]ontrol\b\|[Cc]ontrol:\|assertBites\|[Pp]lanted` | **197** | 208 comment lines | Strong anti-vacuity evidence |

Other parser results (`dups.py`):

- 118 method names recur across more than one file. The common ones (`identityEquality`,
  `anUnknownPackIsANotFound`) come from shared contract-test templates.
- 6 groups or 12 methods have byte-identical bodies of more than 80 chars. Examples:
  ActivationWriteBusyContractTest vs PackWriteBusyContractTest, MissionsEdgeWiringTest vs
  ProfilesEdgeWiringTest, XmlReportTest vs YamlReportTest.
- 22 methods have no recognisable assertion. Most delegate to helper asserts. Two are genuine:
  - `EffectiveReadBudgetTest.anEffectiveReadOverTenPacksAndTwoThousandArtifactsReportsItsP95` (lines 41-64)
    only prints a p95 and is explicitly "report-only".
  - The golden `rewriteTheFile` methods are update tools, skipped by assumption.

Gherkin:

- 78 steps compare a whole response body exactly. The README says this includes "the `detail` sentences",
  at scenarios/README.md:44-45.
- 45 steps pin a `detail` with `is "…"` and 100 with `contains "…"`.
- 16 steps pin `title`.
- 1,839 steps assert a status or code.

### 2a. Commit-type mix of test edits (git history, 2,477 commits)

| Type | Test-file edits | Share |
|---|---|---|
| feat | 2,561 | 56.2% |
| test | 720 | 15.8% |
| fix | 645 | 14.1% |
| refactor | 422 | 9.3% |
| docs/style/build/ci/chore/other | 211 | 4.6% |

Refactor-driven churn of tests is low, at about 9%. The largest refactor ripples:

- 60ed8cbef touched 45 test files, with tests -2,469/+1,304. It deleted PackPolicy together with its tests.
- 840ec49a7 touched 44 test files, with +96/-49, mostly 99 changed import lines (a package move).
- 7106bec90 touched 38 test files and changed a type.

These are type and package changes that any compiling test must follow. They are not assertion rewrites.

Mutation-driven test commits ("kill", "survivor", "PIT"):

- 93 commits before the 2026-11-20 ban, and essentially none after it (3b49f6637 comes from the weekly report).
- I read the sampled kill commits (e480ff239, f6ec20079, 815742bc9, c3a1edd0f). They add behavioural rows
  with controls. One of them states "No test exists only for a mutant" (f6ec20079).
- The one weak spot is 815742bc9 `LocationTest`. Part of it is record-equality checks that exist to clear
  kernel.validation of survivors. Low value, low cost.

## 3. Stratified sample (step 2)

**Method.** `git ls-files "<module>/*Test.java" | sort | shuf -n 6 --random-source=<(openssl enc
-aes-256-ctr -pass pass:20261208 -nosalt </dev/zero)`, using the same seeded stream for each stratum.
For build-logic/scripts, `*Test.kt` and `test_*.py` were pooled.

| Stratum | Drawn | Lines / tests / edits (commit types) |
|---|---|---|
| packs | PackRegistrationSpecialFileTest | 53/1/1 (feat) |
| | StorageRulesetsTest | 564/18/8 (feat 6, refactor 1, fix 1) |
| | GlossaryAndSkillCorpusTest | 265/4/10 (test 5, feat 2) |
| | StyleguideControllerTest | 288/9/18 (feat 9, fix 6) |
| | PackDocumentFilesTest | 193/13/1 |
| | DirectiveControllerTest | 322/11/17 (fix 7, feat 7) |
| activations | ActivationRuntimeHintsTest | 127/7/5 (feat) |
| | FileActivationRepositoryTest | 168/9/3 |
| | ActivationWriteWarningsTest | 239/12/5 |
| | ActivationBodyAdviceTest | 304/20/7 |
| | ActivationServiceTest | 752/44/9 (feat 8, refactor 1) |
| | NodeRefTest | 51/4/1 |
| deployable | ActivationStorageWiringTest | 48/2/1 |
| | RegistrationAuditWiringTest | 182/2/2 |
| | ActivationWriteBusyContractTest | 79/1/1 |
| | ActivationRestartTest | 97/1/4 |
| | ProblemResponsesTest | 399/20/17 (fix 9, feat 8; 14 controls) |
| | ShippedConfigurationTest | 375/9/4 |
| kernel | IdentifierGrammarTest | 186/9/5 |
| | ReasonTest | 78/6/1 |
| | RelationshipTest | 223/13/5 |
| | CostTierTest | 38/3/1 |
| | KindRefTest | 72/4/3 |
| | OriginTest | 42/4/1 |
| artifacts-edge | AssetsControllerTest | 239/6/4 |
| | ExampleVocabularyInForceTest | 138/3/3 |
| | ActivationsArtifactsVocabularyTest | 74/2/1 |
| | EffectiveGlossaryReadsTest | 359/9/2 |
| | PayloadResponsesTest | 118/7/4 |
| | GlossariesControllerTest | 241/5/3 |
| contracts/src | CheckReleaseGateTest | 282/20/12 |
| | ReleaseGateTest | 980/95/14 |
| | IdentifierPatternParityTest | 197/5/1 |
| | BundleDocumentTest | 155/6/1 |
| | ClosureCheckerTest | 719/86/9 |
| | ActivationConfigMirrorTest | 136/3/2 |
| scenarios | layer-merge.feature | 594/7 scen./6 (7 controls) |
| | pack-removal.feature | 1,340/35/23 |
| | activation-ruling-changes.feature | 541/10/7 |
| | service.feature | 201/11/10 |
| | activation-retired-keys.feature | 70/2/1 |
| | journey-06-publish-a-pack.feature | 91/5/5 |
| build-logic/scripts | RegexRecursionGuardTest.kt | 379/6/12 (test 4, fix 4, refactor 3) |
| | test_change_detectors.py | 107/4/1 |
| | test_check_docs.py | 385/25/12 |
| | PackDoctorLicencesTest.kt | 85/4/2 |
| | ModuleDependencyAllowlistTest.kt | 145/11/8 |
| | OpenPacksCheckoutTest.kt | 57/6/1 |

The random draw is mostly ordinary, behaviour-level tests: a request in, and a code, pointer, status and
stored state checked. Edits are driven by feat and fix, not refactor. Of 48 drawn files, only these show any
proxy-shaped trait:

- **KindRefTest** reflects over the public static methods of `KindRef`. This is a table-completeness check
  ("every NodeKind has one factory"). It is legitimate, but it is coupled to the method layout.
- **ActivationRuntimeHintsTest** keeps a hand list mirroring production DTOs. It is compensatory for having
  no native-image run in unit tests, and MixInHintsGateTest backs it up.
- **ActivationWriteBusyContractTest** keeps a hand list of 8 write operations. A new write would be missed
  silently. Its body is identical to PackWriteBusyContractTest.
- **RegexRecursionGuardTest** is a heuristic source-text ReDoS lint. Its allow-list pins each finding's exact
  detail text, so it is a deliberate line/text-pinned ratchet.
- **OriginTest / ReasonTest** include record-accessor checks. Low value, low cost.
- **activation-retired-keys.feature** is behavioural, with a positive control. But its header says it lives in
  its own file *because RetiredNamesScanTest admits a retired name only in listed files*. That is a scan test
  dictating where specification files live.

## 4. Test families: purpose, discrimination and classification

Evidence levels: E1 suspicious artefact, E2 purpose mismatch in context, E3 history links it to proxy
behaviour, E4 material consequence shown, E5 recurrence across independent cases.

| # | Family (examples) | Failure detected / guarantee protected | Discriminates a plausible defect? | Survives a behaviour-preserving refactor? | Duplicated elsewhere | Cost and history | Classification | Evidence |
|---|---|---|---|---|---|---|---|---|
| F1 | Behavioural unit and slice tests (the bulk: controllers, services, storage, kernel values) | Refusal codes, pointers, stored state, ordering. Explicit in FR/ADR Javadoc | Yes. Probes M1, M2, M3, M5 caught (§5). Many tests have controls | Yes, apart from message text (F7) | Partly, by scenarios | Edits are 56% feat and 14% fix | **Legitimate assurance** | – |
| F2 | Gherkin contract scenarios (94 files, 1,039 scenarios), run by `CharterContractSuite` with response-schema conformance | Contract behaviour on the wire. Charter: "scenarios drive the implementation" | Yes. Most carry positive/negative twins ("the same document without the key registers") | Yes for status, code and pointers. No for exact `detail` text (78 whole-body compares, 45 exact details) | Heavily overlaps unit tests and goldens on wording | pack-removal.feature: 23 edits | **Legitimate assurance**. Wording part is a **deliberate trade-off** with **recurring cost** | E1 |
| F3 | ArchUnit HexagonalArchitectureTest plus 8 smaller ArchUnit classes | Ring and dependency rules (ADR-0006/0035). Explicit | Yes. 107 `assertBites` calls prove each of 58 rules fails on a planted violator (121 bad-fixture classes) | Yes by design: these are dependency rules, not names. Exception: OneClosureFaultTypeTest's `haveSimpleName("CompositionFault")` | No | 2,622 lines, 32 edits (feat 15, test 9, refactor 3). Grows with every module | **Legitimate assurance / deliberate trade-off** (high but justified cost) | – |
| F4 | Retired-name and rename scans over source or repo text: RetiredNamesScanTest, RetiredFieldNamesTest, RetiredMissionFieldNamesTest, NoPackCheckSurfaceTest, MissionTypeCorpusTest.theMigrationHarnessIsGone (:262-270), ProcedureAndGuideCorpusTest.theMigrationHarnessIsGone (:104-109), OneClosureFaultTypeTest | That a retired or renamed identifier never reappears. Charter: "no legacy reader, no alias" | Weakly. Each has a *runtime twin* that already refuses the retired shape: RetiredFieldNamesTest's Javadoc names `ProcedureYamlTest#theRetiredShapeIsRefusedAtLoad`, and RetiredMissionFieldNamesTest names `RetiredFilesTest`. A scan catches a name, not a behaviour. RetiredNamesScanTest:89-113 and NoPackCheckSurfaceTest:152 do have planted positive controls | **No**. Key-literal positivity pins break if keys move to a constants class (RetiredFieldNamesTest:34, RetiredMissionFieldNamesTest:54). The `"\"agent_profile\""` ban (RetiredMissionFieldNamesTest:32) forbids a literal that is now a *live* kind token across all of :packs main | Yes: runtime twin, scenarios, classifier-cases.yaml | Few edits each (1-3), but they shape other artefacts: activation-retired-keys.feature:1-5 exists as a separate file because of the scan. NoPackCheckSurfaceTest needs a custom `surfaceTest` task (pack-doctor/build.gradle.kts:100-135) and 17 KEPT exemptions | **Transitional → vestigial**. Policy-guard intent is legitimate; mechanism is **redundant assurance**. Low cost per file, **obstructive** in one case | E2, **E4** (NoPackCheckSurfaceTest made `:pack-doctor:pitest` produce no report: review HIGH in kitty-specs/pack-doctor-coverage-01M7YMQK/tasks/WP02…/review-cycle-1.md:18-29), **E5** (four independent missions: #194 procedures, #194 mission types, slice F #514, pack-doctor rename; a squad reviewer asked for a new scan "because the precedent had one", kitty-specs/mission-type-consolidation-01M65MCK/research/post-plan-squad/reviewer.md:174) |
| F5 | Reflection shape pins: ArtifactKindTest.theRegistryHoldsOnlyTheFactsItsConsumersRead (:50-60, exact public-method set plus no nested classes), OneClosureFaultTypeTest.everyFactoryTakesTheOrigin, WorktreeTokenTest field scan | That the type exposes exactly these members ("only the facts its consumers read") | **No behavioural defect**. It detects API growth | **No**. Probe R1 adds a harmless public method and ArtifactKindTest fails (§5) | – | 1 test, low edit cost. History: the "red first" commit cb8bb5b1c for the *refactor* "one kind registry" was red **only** through this pin. The behavioural parity test passed at the red commit (kitty-specs/layer-merge-and-effective-reads-01M6R0J6/tasks/WP02-a0-kernel-kind-registry/review-cycle-2.md:35). The reviewer flagged the claim | **Proxy-induced** (red-first on a refactor satisfied by a shape pin), **misleading** as TDD evidence. Low cost | E1, E2, **E3**, **E4** (R1). Not E5: a scan of 41 "red first" commits found no other structure-only red (they used filesystem-state `doesNotExist`, which is behavioural). Commit 1881eabbc also retired "a reflection shape pin, a constructor pin" |
| F6 | Contract-prose pins: ContractDescriptionsTest (74 lines, 17 edits) | That contract `description` prose says certain sentences and **not** 9 historical ones (`doesNotContain("stay reserved (ADR-0020 D8)")`, "Only the two effective reads", …, :37-62) | Partly. "Compensatory": no schema keyword can express dispatch rules. The `doesNotContain` list only guards against reintroducing old wording | No. Rewording a sentence fails it | Contract descriptions are also reviewed. RefusalExamplesTest checks codes, not prose | 17 edits, all feat or behaviour-driven (each time a code became raised). 74e1f7544 shows a squad finding narrowing a pin to "the removed sentence only" | **Compensatory** (contains) plus **vestigial** (accumulating doesNotContain). **Recurring cost** | E1, E2, E3 (the edit stream tracks behaviour, so it is a shadow of ReservedRefusalCodesTest) |
| F7 | Wording pins: WordingTest ("one test per row of the plan's detail vocabulary, with the exact text"), 107 `hasMessage("…")`, 35 exact `detail()` checks, scenario detail compares, contract examples carrying detail text | Exact human-readable `detail` text. Implied as contract by scenarios/README.md:44-45 and plan R2 "one code and one wording per pack fault" (#554) | Yes for wording regressions, which the project treats as contract | No. A reword is a breaking test change by design | **Yes, 3-5x**: one sentence ("a pack holds only regular files…") sits in 3 tests, 4 docs and 1 changelog. One wording change (89029f5d5) touched 52 test/feature/golden files. Probe W1 timed out; static count in §5a | High. Ripple per wording change | **Deliberate trade-off** with **redundant assurance**, **recurring cost** | E1, E2, E4 (ripple counts) |
| F8 | Golden snapshots: SurfaceGoldenTest, ValidateGoldenTest, CompositionGoldenTest, SurfaceSubsetTest (frozen `registration-before-wp12.json`) | Byte-for-byte answers of registration, compose and validate for planted packs; characterisation for the #554 unification refactor | Yes, any change. Discrimination is by reviewer reading the diff (`-Dgolden.update=true`) | No. Every wording or ordering change rewrites them | Yes, with scenarios, WordingTest and FullPassParityTest | surfaces.json: 16 rewrites in 9 days, mostly feat. Kept after #554 landed | **Transitional** (refactor characterisation) **turning to recurring cost**. Fine while reviewers read diffs | E1, E3 (rewrite stream) |
| F9 | Contract↔code agreement: ReservedRefusalCodesTest (29 edits), WireTokenParityTest, TermCopiesParityTest, EndpointTableAdrTest (parses ADR-0077's Markdown table), XSourceCitationsTest, ExamplePackCoverageTest | Drift between contract, ADR, schema and code. Explicit (charter "living documentation", "never break the contract") | Yes. Each fails on one-sided drift. ExamplePackCoverageTest has a control (:43-55) | Mostly. EndpointTableAdrTest couples to ADR prose syntax | Low | ReservedRefusalCodesTest edits are 24 of 29 feat (a feature must flip `raised`), which is the intended cost. ExamplePackCoverageTest drove the creation of example pack `org-mandate` (operator ruling, status.events.jsonl WP06) | **Legitimate assurance**. ExamplePackCoverageTest is a coverage proxy aligned with the round-trip guarantee (**deliberate trade-off**) | E1 for EndpointTableAdrTest |
| F10 | Meta-tests of the suite: RequiredNotHeldCoverageTest (fails when the count of scenarios asserting `requiredNotHeld` drops to 0), UndefinedStepGuardTest, ReservedOperationCoverageTest, HookOrderTest | That assurance on a hard-to-reach path is not silently lost | Indirect. They count tests rather than test behaviour | Yes | – | Low | **Compensatory**. Counting scenarios is a proxy, but a declared, narrow one | E1 |
| F11 | Report-only measurement: EffectiveReadBudgetTest:41-64 | Nothing. It prints a p95 vs budget | No | n/a | – | Runs in every `test` pass and counts as a green test | **Low value & low cost**, slightly **misleading** (named like a gate) | E1, E2 |
| F12 | Mutation-kill additions before the ban (e480ff239, f6ec20079, 815742bc9, 040b776ed, c3a1edd0f) | Behaviours PIT found untested | Mostly yes (behavioural rows with controls). LocationTest/ReasonCode equality rows are low value | Yes | – | Stopped after the 2026-11-20 ban (charter.md "No PIT in mission work") | **Legitimate** with a small **proxy-induced** tail (record equality to reach "no surviving mutant", 815742bc9 title) | E3 (commit titles name the score), mitigated by the operator ban |
| F13 | Mockito interaction pins: `verify(packs, times(1)).held(…)` + `verifyNoMoreInteractions` (ExampleVocabularyInForceTest:91-92, PacksVocabularyTest:102-121) | Calls a port exactly once (a performance/IO guarantee) | Yes for N+1 reads; implementation-coupled | No, if caching or batching changes | – | 3 files | **Deliberate trade-off**, low cost | E1 |
| F14 | build-logic and Python tool tests | Gate logic (mutation floors, licences, module allowlist, docs checks) | Yes. Tool behaviour on fixtures | Yes | – | Low | **Legitimate** | – |

## 5. Mutation and refactor probes (kernel module, isolated copy)

- Build: a cold Gradle 9.8.1 with dependency download succeeded on the first attempt, in about 10 min.
- Each probe ran `./gradlew :kernel:test --continue`, which executes all 38 classes (3,133 test executions).
- The baseline was green.
- Script: `scratchpad/probe.sh`. Each probe applies one `sed`, runs, reads the
  JUnit XML and reverts.

| Id | Production line (copy) | Mutation | Guarding test | Result |
|---|---|---|---|---|
| M1 | kernel/domain/CostTier.java:54 `compareTo(other) <= 0` | `< 0` | CostTierTest | **Caught** (1 failure, CostTierTest) |
| M2 | kernel/domain/Pep440Range.java:191 `~=` lower bound `compare(held,target) >= 0` | `> 0` | Pep440RangeTest | **Caught** (2 failures). The CSV table has no `~=1.4.5, 1.4.5` row; the case is caught by other rows / `admits.tsv` |
| M3 | kernel/domain/ArtifactKind.java:128 `fromToken` exact `equals` (Javadoc: "a token that differs only in case … is not a kind") | `equalsIgnoreCase` | ArtifactKindTest | **Caught** (18 failures) |
| M4 | kernel/domain/RelationType.java:125 `fromToken` `equals` | `equalsIgnoreCase` | RelationTypeTest | **Not caught** in :kernel (0 failures). Probably masked upstream: graph-shard.schema.json:435 restricts `relation` to a lower-case enum before the token is parsed, so it is near-equivalent at system level. Unit-level gap, low risk |
| M5 | kernel/validation/Location.java:31 "a JSON pointer starts with '/'" check | `!pointer.startsWith("/")` → `pointer.startsWith("//")` | LocationTest (added by mutation-kill commit 815742bc9) | **Caught** (1). A first variant `false && …` was refused by Error Prone `ComplexBooleanConstant` with `-Werror`, so it did not compile |
| R1 | kernel/domain/ArtifactKind.java: **behaviour-preserving** addition of a public method `resolvesWithItsPack()` returning `!activatable` | refactor, not a defect | ArtifactKindTest.theRegistryHoldsOnlyTheFactsItsConsumersRead | **Fails** (1 failure). The shape pin rejects a harmless API addition: friction, as DIRECTIVE_041 defines it |
| W1 | packs/application/PackRefusals.java:145 `"Pack " + id + " was not found."` | `" is not registered."` (same code/status, prose only) | packs unit tests | **Not run to completion** (10-min cap); static fallback in §5a |

Summary:

- Behavioural mutants: 4 of 5 caught. The survivor is near-equivalent.
- Behaviour-preserving refactor: 1 of 1 broke a test (the F5 shape pin).
- No score-only verdict is drawn from these.

### 5a. W1 (wording ripple)

**Not completed.** The single honest attempt, `./gradlew :packs:test` on the mutated copy, hit the
10-minute cap (rc=124) while it was still compiling and running the 403-class packs suite. It produced no
test results. Following the brief, I did not retry.

Static fallback: the sentence family "Pack <id> was not found." is built at 6+ main-code sites. It is pinned
by **one** scenario line (contracts/charter/scenarios/artifacts.feature:751, a whole-body compare) and by
**no** unit test (`git grep 'was not found' -- 'service/*/src/test'` finds nothing). So F7 wording ripple is
concentrated in the pack-fault vocabulary of #554 (WordingTest, goldens, registration scenarios), not
spread across every message. This is counter-evidence against a blanket wording-pin habit. The 52-file
ripple of 89029f5d5 is the upper bound observed.

## 6. Incidental-shape pinning in fixtures, examples and contract examples (step 4)

- **Whole response bodies compared exactly.** In 78 scenario steps the order of arrays and the `detail`
  sentences are included (scenarios/README.md:44-45). Order is often contractual here, since the contract
  defines the orderings. Detail prose is a choice.
- **Contract examples carry detail prose.** One example is contracts/charter/responses/ArtifactNotFound.yaml:28-65
  ("Pack qa has no directive GUARD."). The same sentence family is built in 6+ separate main-code sites
  (PackRefusals.java:145, PackSummaryQuery.java:168, PackDirectories.java:196, …). No test ties contract
  example prose to service output: RefusalExamples only checks codes. So the examples' prose is pinned by
  nothing, while the service's prose is pinned by many tests. This is an asymmetry, not over-pinning.
- **Goldens pin everything byte for byte**, including ordering and wording (F8).
- **Javadoc text.** I found no test that asserts Javadoc text. Commit 9b0e20de1 moved a Javadoc so that it
  is attached to its rule (a style/doclint concern). ContractDescriptionsTest pins *contract* description
  prose (F6).
- **Field order.** I found no assertion on YAML field order. The round trip compares meaning under ADR-0036,
  not bytes, which runs against incidental-shape pinning.

### Refactor-specific tests (prove a refactor happened)

- OneClosureFaultTypeTest: "CompositionFault is gone", checked by simple class name.
- ArtifactKindTest:50-60: exact public member set.
- MissionTypeCorpusTest:262-270: `src/migration` does not exist, and `build.gradle.kts` does not contain the
  substring "migration".
- ProcedureAndGuideCorpusTest:104-109: the migration package is not on the classpath.
- RetiredNamesScanTest, RetiredFieldNamesTest, RetiredMissionFieldNamesTest, NoPackCheckSurfaceTest.

RelationTypeTest.theRetiredRelationsAreGone looks like a member of this group but is behavioural, since it
calls `fromToken`. It does not belong in the list.

`doesNotContain("migration")` in build.gradle.kts is obstructive by construction: any future task that names
"migration", such as a data migration, fails a test about a deleted harness.

## 7. Counterexamples: tests that caught real defects (step 5)

- **0b8debb8b** fix(packs): "Red run (before the fix): GovernanceWalkTest > aHeldEdgeOfOneParent…
  FAILED". A real ordering defect, shown red, then fixed.
- **kitty-specs/layer-merge-and-effective-reads-01M6R0J6/research/pr-c-working-notes/wp28-handoff.md:60**:
  "A test written red caught a real defect in my first green: `Enhancement.enhancedBy` relied on the walk's
  order".
- **kitty-specs/layer-merge-and-effective-reads-01M6R0J6/research/handover-followups-2026-11-09.md:85**:
  verifyAll "caught a stale client fixture".
- **docs/changelog/2026-11-25-packs-contract-files-frozen-under-a-release.md:27**: the service release gate
  caught a contract change.
- **Squad review, kitty-specs/client-java-and-generate-your-own-01M6P952/squad-pre-merge.md:18**:
  `ClientOutputTest` skipped a missing directory silently. The project found and fixed a *vacuous* test.
  This is counter-evidence of active anti-fake-green review.
- **c87035b6f, fae645c75**: walk-order and merge-winner defects, each fixed with a new red test or @contract
  scenario.
- **Self-correction against proxies.** 1881eabbc retired "prose pins of schema and contract text, a reflection
  shape pin, a constructor pin and a duplicate ordering test". ef7b396e7 "retire the duplicate and
  level-masked tests" (-500 lines). The PIT ban came on 2026-11-20.

## 8. Limits

- **Probes.** Only the kernel probes (M1-M5, R1) ran. W1 (packs) timed out at the 10-minute cap with no results. I made no probes in activations, deployable,
  scenarios or Python tests, because of time and build cost.
- **Survival of M4 at system level** is inferred from the schema enum, not run.
- **Regex counts** are lexical. "Files" columns over-count, for example README.md inside pack fixtures. The
  per-family judgements rest on hand reading of the named files and their histories, not on the counts.
- **Commit types** come from Conventional-Commit prefixes. "feat" commits can contain refactors, and squash
  merges (for example aa1ae67bc) hide finer causes.
- **Motive is not inferred.** E3 links rest on recorded review notes and commit text, not on source alone.
- **The "red first" scan** used a lexical filter on added lines. Structure-only reds expressed differently
  may be missed.
- **Sample size.** 48 randomly drawn files, plus about 25 top hits read by hand, out of 741 + 94 + 19.
