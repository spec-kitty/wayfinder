---
title: "Operation Crime Scene: charter churn and change coupling (CS3)"
description: Working file of the charter stream - commit mix, churn hotspots, coupling, gates and three hotspots.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 33
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** A working file of the charter research stream: churn and change coupling. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `work/cs3-churn.md` (sha256 `ed6937d7f17a` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.

# CS3: change friction and compensatory or proxy-induced burden, spec-kitty-charter

Scope: full history of `/home/user/spec-kitty-charter`, 2,477 commits, 2026-10-13 to 2026-12-08, HEAD `174a07290`.
This was read-only. Every script and raw output is in `/home/user/crime-scene-charter/work/` (list at the end).
Governance baseline: `.kittify/charter/charter.md`, read first.

**Overall answer.** The history shows change friction, but it is concentrated, not systemic. Most churn is
legitimate evolution of a young domain model. Three areas show real burden:

- **Proxy-induced (E4):** the mutation-floor gate. A score was used as an acceptance criterion and drove hour-long
  local runs, so the operator added a governance rule against it.
- **Proxy-leaning (E3 and E5, low magnitude):** the ADR-0058 complexity and method-length gate. Code and tests were
  reshaped to fit the metric, and one attempt to park suppressions was caught.
- **Compensatory, then transitional (E4 and E5):** parallel sessions colliding on shared index files and ADR numbers.
  ADR-0047 removed most of this by design.

`(landing)` fold work is numerous (23% of commits) but small: 2.7% of churned lines, median 20 lines per commit, and
81% of it re-edits files the same PR had already touched. It reads as ordinary pre-merge review polish, not as a
burden mechanism. The governance amendments of 11-20, 11-22 and 11-25 did **not** measurably raise fold churn.

## Method and caveats

- **PR grouping.** PRs land by rebase (`gh pr merge --rebase --auto`, per ADR-0047), so every commit of one landed
  PR shares a committer timestamp. There are 272 such groups: 222 have more than one commit and 50 have one. A
  "group" below is a landed PR, or a direct push.
- **Classifier.** `cs3_classify.py` sorts paths into these categories:
  - `prod`: `service|client-java|contracts/**/src/main`
  - `test`: `src/test*/java`, `build-logic/src/test`, `tests/`
  - `fixture`: `src/test*/resources`, `packs/`, `*/examples/`, `contracts/{lint,compat}/fixtures`,
    `contracts/offering/corpus`
  - `scenario`: `contracts/charter/scenarios`, `*.feature`
  - `contract`: the rest of `contracts/`
  - `changelog`: `docs/changelog`, `CHANGELOG.md`
  - `adr`: `docs/adr`
  - `docs`: other docs and the site
  - `mission`: `kitty-specs`, `.kittify`, `kitty-ops`
  - `build`: CI, Gradle, `config`, `scripts`
- **Renames.** Churn is computed with `--no-renames`, so moves count as a delete plus an add. With `-M` the total is
  1,169,616 lines instead of 1,302,380 (about 10% less). Hotspot rankings barely change: `service/packs/src/main` is
  149.8k lines without rename detection and 145.1k with it.
- **Churn is not proof.** Edit counts are normalised by current size and by co-changed behaviour, and every hotspot
  was read by hand before it was classified.

## 1. Commit mix over time, and the governance amendments

Totals:

| Commit kind | Commits | Share of all commits |
|---|---|---|
| `(landing)` scope | 581 | 23.5% |
| Subject mentions fold or squad | 132 | 5.3% |
| `style` | 17 | 0.7% |
| Revert, undo or restore wording | 10 | 0.4% (only 2 are real reversals) |
| Changelog in the subject or scope | 112 | 4.5% |

The first `(landing)` commit is on 2026-10-14 (day 2), so the convention is not a product of the amendments.

**Weekly mix** (Monday-based weeks; `cs3_q1.out`):

| week | n | landing | fold/squad | style | revert | changelog | docs-type | test-type | feat | fix | refactor | touches prod |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10-12 | 57 | 32% | 4% | 0% | 0% | 4% | 54% | 4% | 2% | 11% | 0% | 2% |
| 10-19 | 304 | 27% | 2% | 1% | 1% | 5% | 38% | 12% | 9% | 17% | 3% | 32% |
| 10-26 | 308 | 16% | 9% | 1% | 0% | 7% | 43% | 13% | 15% | 14% | 1% | 29% |
| 11-02 | 476 | 33% | 3% | 0% | 1% | 5% | 41% | 14% | 11% | 16% | 4% | 30% |
| 11-09 | 836 | 25% | 8% | 1% | 0% | 4% | 31% | 17% | 12% | 15% | 6% | 30% |
| 11-16 | 351 | 9% | 3% | 0% | 0% | 1% | 31% | 16% | 11% | 12% | 9% | 34% |
| 11-23 | 119 | 20% | 5% | 2% | 1% | 7% | 39% | 20% | 10% | 10% | 8% | 31% |
| 11-30 | 22 | 14% | 0% | 0% | 0% | 18% | 55% | 0% | 5% | 0% | 0% | 0% |
| 12-07 | 4 | 50% | 0% | 0% | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0% |

**By governance period, per commit:**

| period | n | landing | fold/squad | style | changelog | refactor | touches prod |
|---|---|---|---|---|---|---|---|
| P0 before 11-10 | 1271 | 26% | 6% | 1% | 6% | 3% | 31% |
| P1 11-10 (canonical model) | 146 | 17% | 2% | 1% | 3% | 2% | 30% |
| P2 11-11 to 11-19 (issue rules) | 819 | 21% | 5% | 1% | 2% | 7% | 28% |
| P3 11-20 to 11-21 (no PIT) | 83 | 22% | 0% | 0% | 2% | 13% | 36% |
| P4 11-22 to 11-24 (fold nits) | 24 | 62% | 8% | 0% | 17% | 8% | 38% |
| P5 11-25 onward (no reviewer sessions) | 134 | 19% | 4% | 1% | 7% | 7% | 25% |

**By governance period, per landed PR group** (`cs3_q1c.out`):

| period | groups | landing commits per group | landing share of the period's churned lines | fold/squad commits per group |
|---|---|---|---|---|
| P0 | 147 | 2.22 | 3.1% | 0.53 |
| P2 | 72 | 2.50 | 2.1% | 0.62 |
| P3 | 15 | 1.20 | 1.9% | 0.00 |
| P4 | 6 | 2.50 | 2.2% | 0.33 |
| P5 | 30 | 0.87 | 2.3% | 0.17 |

Reading:

- **No increase in fold work after the amendments.** The 11-22 fold-nits rule did not measurably raise fold work. The
  62% `(landing)` share in P4 rests on only 24 commits in 6 groups, so the evidence there is insufficient.
- **Fewer landing commits per PR after 11-25.** After the no-reviewer-sessions rule, the runner folds review findings
  in-session, apparently before it commits. Landing commits per PR fell from about 2.2 to 0.87, while their share of
  churned lines stayed at about 2%.
- **Refactor share doubled after 11-20** (7 to 13%). This matches the closure and pack-validation consolidation
  missions (#554, #632, #639): design consolidation, not fold churn.

**What a `(landing)` commit is** (`cs3_q1b_landing.py`, `cs3_q3b.out`):

- **Small.** Median 20 changed lines and 2 files, against 93.5 lines and 3 files for other commits.
- **What it touches:**

  | Touches | Share of landing commits |
  |---|---|
  | docs, ADRs or changelog only | 32% |
  | production code | 29% |
  | verification files only | 25% |
  | other | 14% |
- **Inside its own PR.** 81% of landing file-touches re-edit a file the same PR group had already changed. This is
  self-correction before merge, not a sweep over old code.
- **Spread across PRs.** 138 of 272 groups have at least one landing commit (median 2.5, p90 9, max 28). Landing
  commits are a median 40% of a group's commits but only 6% of its churned lines (p90 29%).
- **Content by hand sample:**
  - Many are substantive fixes, for example `02d0d7ffa` (serialise registration writes per pack, recheck If-Match)
    and `208a62a3b` (refuse ids over 64 characters).
  - Many are doc-accuracy folds, for example "ADR-0074 calls decision 9 an amendment, cites…".
  - A minority satisfy a metric: ADR-0058 limits, method length, formatter.
- **Gate wording.** By heuristic, about 96 of 581 mention a CI, lint or style gate in the subject or body.

**Classification: legitimate review evolution.** The pattern is mildly compensatory where it satisfies doc or format
gates (see §5). The evidence level is E1 to E2: these are suspicious artefacts only.

## 2. Churn hotspots by file and directory

Category totals (`cs3_q2.out`):

| category | files now | lines now | file-touches | churn lines | churn ÷ current size |
|---|---|---|---|---|---|
| test | 996 | 208,673 | 5,468 | 348,657 | 1.7 |
| mission (kitty-specs, .kittify, kitty-ops) | 3,310 | 306,185 | 4,065 | 321,823 | 1.1 |
| prod | 1,039 | 136,402 | 4,719 | 236,156 | 1.7 |
| fixture | 1,048 | 59,614 | 3,276 | 146,347 | **2.5** |
| docs | 212 | 50,899 | 1,926 | 72,392 | 1.4 |
| scenario | 98 | 39,911 | 737 | 51,855 | 1.3 |
| contract | 427 | 29,040 | 2,314 | 51,382 | 1.8 |
| adr | 86 | 21,427 | 899 | 30,123 | 1.4 |
| build | 109 | 18,404 | 696 | 27,244 | 1.5 |
| changelog | 192 | 11,245 | 519 | 13,495 | 1.2 |

Fixtures turn over the most: 2.5 times their current size. Much of this is example packs and open-packs corpus
copies that were vendored, re-pinned and later deleted (`packs/qa`, `packs/internal`, about 35k churned lines). That
matches the 11-10 and 11-11 rulings: canonical shape, then the example-pack round trip of ADR-0070. It is
**transitional**, not rework.

Top live hotspots in each category (edits, churn, size, churn ÷ size):

| category | file | edits | churn | size | churn ÷ size |
|---|---|---|---|---|---|
| prod | packs/infra/storage/DomainRepositoryService.java | 87 | 3,950 | 680 | **5.8** |
| prod | packs/infra/storage/FilesystemPackStore.java | 64 | 3,593 | 1,739 | 2.1 |
| prod | packs/infra/storage/WholePackStore.java | 55 | 3,338 | 870 | 3.8 |
| prod | packs/domain/PackCompositionResolver.java | 42 | 3,151 | 1,359 | 2.3 |
| prod | kernel/domain/RefusalCode.java | 28 | 543 | 363 | 1.5 |
| test | packs/.../FileSystemPackInspectorTest.java | 60 | 3,331 | 2,113 | 1.6 |
| test | deployable/HexagonalArchitectureTest.java (ArchUnit) | 32 | 3,188 | 2,622 | 1.2 |
| test | packs/domain/PackCompositionResolverTest.java | 29 | 2,673 | 901 | 3.0 |
| test | deployable/ReservedRefusalCodesTest.java | 29 | 744 | 372 | 2.0 |
| fixture | contracts/charter/examples/_index.yaml | 37 | 117 | 99 | 1.2 |
| fixture | packs/src/test/resources/golden/surfaces.json | 16 | 6,474 | 2,340 | 2.8 |
| fixture | examples/EffectiveAgentProfileRead.java-jenny.yaml | 12 | 904 | 324 | 2.8 |
| scenario | contracts/charter/scenarios/README.md | 69 | 770 | 560 | 1.4 |
| scenario | scenarios/errors.feature | 44 | 861 | 377 | 2.3 |
| contract | schemas/CharterRefusalCode.yaml | **90** | 1,904 | 1,234 | 1.5 |
| docs | docs/guides/service-build.md | **97** | 1,494 | 798 | 1.9 |
| docs | docs/api/service-contract.md | 81 | 1,286 | 512 | 2.5 |
| docs | docs/plans/roadmap.md | 52 | 757 | 201 | 3.8 |
| adr | docs/adr/README.md (index) | 63 | 425 | 55 | **7.7** |
| adr | ADR-0062 nightly mutation floor | 25 | 705 | 539 | 1.3 (12 amendments) |
| changelog | docs/changelog/README.md (index) | 65 | 183 | 25 | **7.3** |
| changelog | contracts/charter/CHANGELOG.md | 52 | 3,888 | 3,606 | 1.1 |
| build | service/packs/build.gradle.kts | 42 | 716 | 302 | 2.4 |
| mission | .kittify/charter/charter.md | 25 | 277 | 159 | 1.7 |

Directories: `service/packs/src/test` (226.7k churned lines) and `service/packs/src/main` (149.8k) dominate. These
are the pack-storage and validation core, where the canonical-model work happened. Normalised by size they are 1.69
and 1.79. That is above the comparators in §8 (1.06 to 1.10) but not extreme.

**Refusal-code registry cluster.** The 90 commits that touch `CharterRefusalCode.yaml` co-change:

| File | Co-changes |
|---|---|
| `errors.feature` | 36 |
| `scenarios/README.md` | 28 |
| `openapi.yaml` | 22 |
| `ReservedRefusalCodesTest` | 19 |
| `RefusalCode.java` | 18 |
| `RefusalHandler` | 14 |

The median edit to the YAML is 11 lines. This is a hand-mirrored enum with a parity guard: real but intended
coupling. #293 (`ed08ec84f`) made the guard read the contract, so a new code no longer needs a test edit. That
lowered the friction. **Classification: legitimate evolution.**

## 3. Coupling between tests, production code and docs

**Per commit** (708 commits touch production Java under `service/**/src/main`; `cs3_q3.out`):

| co-changed | commits with at least one | median files | p90 | max |
|---|---|---|---|---|
| test | 82% | 2 | 13 | 194 |
| fixture | 18% | 0 | 2 | 690 |
| scenario | 23% | 0 | 2 | 18 |
| contract | 28% | 0 | 5 | 57 |
| docs | 18% | 0 | 1 | 37 |
| changelog | 10% | 0 | 0 | 3 |
| adr | 10% | 0 | 0 | 19 |
| verification (test + fixture + scenario) | 84% | 2 | 20 | 885 |
| docs + changelog + adr + mission | 26% | 0 | 2 | 66 |

By the size of the production diff:

| prod Java lines | commits | median verification files | p90 | median doc files | p90 | median (verification + doc lines) ÷ prod line |
|---|---|---|---|---|---|---|
| 0 to 5 | 45 | 1 | 3 | 0 | 7 | 2.8 |
| 5 to 20 | 142 | 1 | 3 | 0 | 1 | 1.4 |
| 20 to 100 | 225 | 2 | 7 | 0 | 2 | 1.1 |
| 100 to 500 | 186 | 5 | 20 | 0 | 3 | 1.2 |
| 500 or more | 110 | 16.5 | 74 | 0 | 4 | 1.3 |

**Per landed PR group** (115 groups touch production Java; `cs3_q3b.out`). Of these groups, the share that co-change
each category:

| Category | Groups that co-change it |
|---|---|
| test | 99% |
| changelog | 87% |
| mission | 82% |
| docs | 80% |
| adr | 72% |
| contract | 65% |
| fixture | 54% |
| scenario | 49% |

Median files per group: 15 test, 1 changelog, 2 ADR, 3 docs, 5 mission.

| group prod Java lines | groups | median verification files | p90 | median doc files | p90 | share with a changelog entry |
|---|---|---|---|---|---|---|
| under 20 | 6 | 3 | 8 | 2.5 | 9 | 50% |
| 20 to 100 | 14 | 6.5 | 15 | 2 | 6 | 64% |
| 100 to 500 | 34 | 10 | 40 | 8.5 | 38 | 100% |
| 500 to 2000 | 26 | 23 | 110 | 31 | 66 | 81% |
| 2000 or more | 35 | 96 | 338 | 70 | 133 | 94% |

**Small diffs with a wide footprint** (under 20 production lines; full table in `cs3_q3.out`):

- `e4ce6a587`: 4 production lines; 10 docs, 12 mission, 2 ADR files. An operator ruling moves divergences into one
  register.
- `f075e9b06`: 8 production lines; 13 test files. Work-package tags replaced by plain terms.
- `b7dfbdd5a`: 13 production lines; 12 test files. A metrics refactor (#659).
- `a9e75a8c2`: 14 production lines; 4 ADR, 4 docs, 2 changelog files. **ADR renumber 0044 to 0045.**
- `3c679e1b7`: 2 production lines; 10 mission files. ADR citation fix.
- `638a07355`: 10 production lines; 8 test files. `style: palantir-java-format over the review folds`.

Reading:

- **No broad-verification pattern for small behavioural changes.** A median of 1 verification file and 0 doc files
  per commit, and 3 and 2.5 per PR, is proportionate.
- **Wide footprints have non-behavioural causes:** renaming of vocabulary or citations, ADR renumbers, formatter runs.
  The vocabulary and citation renames trace to the "lasting files use plain terms" style and to ADR numbers embedded
  in code (see Hotspot C).
- **Fixed documentation overhead per PR.** About 1 changelog entry, 2 ADRs, 3 docs and 5 mission files come with
  every production PR. This is governance-driven (DIRECTIVE_037 living docs, per-PR changelog, spec-kitty missions).
  **Classification: legitimate, by policy.** It is a cost, but not proxy-induced.
- **Late changelog entries are rare.** In 9 of the 178 groups that add a changelog entry (5%), the entry first
  appears as the last, `(landing)`, commit. 36 landing commits touch changelog wording, for example "word the
  changelog without a spellcheck miss". This is mild compensatory doc compliance.

## 4. Repeat edits to tests and fixtures

Heuristic (`cs3_q4_repeat.py`): an edit counts as non-behavioural when all of these hold:

- its commit touches no production code;
- its type is test, style, refactor, docs or chore;
- it is balanced (additions within ±25% of deletions) or its subject carries rename, rewording or restructuring
  wording.

| Set | Value |
|---|---|
| Verification files ever touched | 3,206 (9,481 edits) |
| Files edited 10 or more times | 161 (142 still live) |
| Non-behavioural edits, all files | 486 (**5%**) |
| Non-behavioural edits, the 161 files | 229 of 2,692 (**9%**) |

Top files by non-behavioural edits (`cs3_q4.out`) have only 3 to 7 such edits each, out of 10 to 69. Examples:

- `scenarios/README.md`: 7 of 69
- `FileSystemPackInspectorTest`: 5 of 60
- `WholePackRoundTripTest`: 5 of 28
- `prompt-fragment-refusals.feature`: 5 of 14
- `MutationFloorsTest.kt`: 4 of 13, with no production change in any of the 13

**Manual check of 10 files:**

| File | Finding | Verdict |
|---|---|---|
| `WholePackRoundTripTest` (28 edits) | Each edit adds a newly modelled kind (#190 to #195, #260, #476, #547). Two landing edits: an ADR-0058 limit split (`f7a4f9dcd`) and an ADR renumber (`ef2ca5735`). Deleted on 11-15 when the flow moved to production code (#555). | Legitimate |
| `whole-pack/expected-red.yaml` (22) | A known-red ratchet that burns down; see below. | Transitional |
| `prompt-fragment-refusals.feature` (14) | Feature growth. One closeout "test vetting" rewrite and one rename of stale test names. | Legitimate |
| `scenarios/README.md` (69) | Append-only index of scenarios and the raised-code register; edits of +3 to +34 lines, each with a feature. | Legitimate registry |
| `errors.feature` (44) | One to three lines per new refusal code. | Legitimate registry coupling |
| `HexagonalArchitectureTest` (32) | Grows by 66 to 453 lines with each new module (artifacts-edge, profiles-edge, pack-validation, routing). Guard growth tracks architecture growth. | Legitimate |
| `examples/_index.yaml` (37) | +1 to +4 lines per new operation example. | Legitimate registry |
| `golden/surfaces.json` (16; 3,186 lines added at once) | A characterisation snapshot added before the #554 consolidation, then rewritten with each deliberate change to the answers (`+342 −414`, `+112 −112`). Snapshot tests risk rubber-stamp regeneration, but each regeneration here belongs to a named behaviour change. | Transitional, guarding a refactor |
| `FileSystemPackInspectorTest` (60) | 48 of 60 edits co-change production code. | Legitimate |
| `MutationFloorsTest.kt` (13) | 0 of 13 with production code; all are mutation-gate apparatus. | Part of Hotspot A |

**The `expected-red.yaml` ratchet.** It was created by `767b6e695` (10-27, #187) with 12 whole kinds
"expected not to round-trip yet", each tied to an issue (#190 to #195). Each mission removed its entry, and the file
was deleted on 11-15 (`1af17980c`). This is the textbook **transitional** allowlist, done well: it fails on an
unexpected red and on a stale entry.

**Conclusion:** repeated rewording or restructuring of assertions is **not** a significant pattern. Repeat edits are
registry growth and feature growth.

## 5. Gates: follow-up commits needed after each gate was added, and guard growth

Guard counts at weekly snapshots (`cs3_q5_guards.sh`; regex counts at the last commit before each date):

| snapshot | check_docs functions | ArchUnit rule declarations | ArchUnit test files | workflows | Gradle task registrations | Checkstyle modules | Checkstyle suppressions | `@SuppressWarnings` (main) | test methods | prod Java lines |
|---|---|---|---|---|---|---|---|---|---|---|
| 10-14 | 9 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10-26 | 9 | 17 | 2 | 5 | 16 | 50 | 0 | 1 | 1,020 | 17,210 |
| 11-02 | 9 | 24 | 5 | 9 | 23 | 50 | 0 | 2 | 2,239 | 38,226 |
| 11-09 | 9 | 33 | 5 | 12 | 31 | 50 | 0 | 2 | 4,103 | 73,377 |
| 11-16 | 9 | 51 | 7 | 14 | 34 | 54 | 0 | 5 | 5,947 | 109,575 |
| 11-23 | 9 | 60 | 7 | 13 | 40 | 54 | 0 | 5 | 6,754 | 125,116 |
| 11-30 and HEAD | 9 | 66 | 10 | 13 | 43 | 54 | 0 | 6 | 7,235 | 132,537 |

The `check_docs.py` count is of `def check_*` functions: 8 documented checks plus one variant.

**Guards grow more slowly than code.** ArchUnit rules per 10k production lines fell from 9.9 to 5.0, and workflows
peaked at 14 and settled at 13. The suppression register held **0 entries** throughout, a deliberate policy
(`config/checkstyle/suppressions.xml` reads "Size: 0 entries"). Guard growth is not runaway.

Follow-up commits per gate (subject or path search; cross-checked by reading):

| gate (introduced) | follow-up commits to satisfy, fix or tune it | note |
|---|---|---|
| docs-cleanliness, `check_docs.py`, cspell, markdownlint (10-14, `e09c6a2ae`) | 27 on the workflow and scripts; 38 on `spelling-words.txt` or `cspell.json` | Steady and small (dictionary additions). The checks themselves are unchanged since 10-14. |
| Checkstyle, Error Prone, NullAway, doclint (10-19, `2cde0b4dd`) | 10 on the Checkstyle config or register; about 6 doclint or Javadoc fix-ups; 17 `style` commits | Low |
| ADR-0058 complexity limits (11-04 attempt, live from 11-12 `6451dc590`) | about 13 refactor or test-split commits, about 1.9k lines, from 11-04 to 11-28 | **Hotspot B** |
| Mutation floors, ADR-0062 (11-05, `88d467024`) | 60 commits on its apparatus; 12 ADR amendments in 15 days; 7 changelog entries; one charter amendment | **Hotspot A** |
| SonarCloud nightly (11-04) | 15 on `sonar.yml`; about 34 subjects; guard tests over the workflow (`SonarWorkflowGuardTest`) | Moderate; guard of a guard |
| Whole-pack round-trip gate (10-27, `767b6e695`) | 22 edits to `expected-red.yaml` (burn-down), 6 to `whole-pack.yml` | Transitional; legitimate |
| Framework-free rule and module dependency allowlist (11-13) | 9 commits | Low |
| Timing budgets (11-07) | 5 commits | Low |

## 6. Reverts and back-and-forth

- **Explicit reversals:** two. `e745486f8` `revert(ci): drop Smetana layout` (10-25), and `e06fac5bd`
  `style(landing): revert the re-wrapped Javadoc in RefusalHandler that changes no wording` (11-28). The second undid
  10 lines that `11813d80c` had re-wrapped the same day: formatter churn. The other eight "restore" subjects are about
  behaviour (cache restore, repairing a crashed commit swap).
- **Line-level ping-pong** (`cs3_q6_pingpong.py`). A pair is counted when a later commit, within 14 days, removes at
  least 2 lines an earlier commit added *and* re-adds at least 2 lines it removed. There are **120 commit pairs over
  82 files**:

  | Category of the reversed file | Pairs |
  |---|---|
  | prod | 45 |
  | test | 42 |
  | mission | 21 |
  | fixture | 11 |
  | docs | 5 |

  Only 18 of the reversing commits are `(landing)`. By reading, the top pairs are design iteration inside a mission:
  for example `6ff89ce32` then `4a3609cde`, two passes at sibling settlement, and `8a44dfc36` splitting
  PackIdentifier. They are not reviewer and author flip-flops.
- **The one notable doc reversal is a claim corrected to match reality.** `6ded98144` (11-04) documented the
  complexity limits as live. `06dea72ee` (11-05) rewrote that: "Neither landed. Say what ships." This is part of
  Hotspot B.

**Conclusion:** back-and-forth is low: about 5% of commits sit in a reversal pair, and most of those are iteration.

## 7. Documentation and mission artefacts against production and test code

Weekly churned lines (`cs3_q7.out`). DOC = docs + adr + changelog + plans. MIS = kitty-specs + .kittify.

| week | prod | test | DOC | kitty-specs | DOC ÷ (prod+test) | (DOC+MIS) ÷ (prod+test) | verification ÷ prod |
|---|---|---|---|---|---|---|---|
| 10-12 | 1,332 | 810 | 8,636 | 2,018 | 4.03 | 11.47 | 12.96 |
| 10-19 | 40,187 | 64,478 | 14,411 | 38,335 | 0.14 | 0.53 | 3.05 |
| 10-26 | 31,684 | 40,676 | 17,619 | 61,516 | 0.24 | 1.13 | 1.89 |
| 11-02 | 50,907 | 66,536 | 23,391 | 70,672 | 0.20 | 0.80 | 1.93 |
| 11-09 | 55,300 | 92,339 | 13,571 | 76,315 | 0.09 | 0.62 | 2.50 |
| 11-16 | 38,438 | 54,934 | 10,083 | 39,072 | 0.11 | 0.53 | 2.05 |
| 11-23 | 18,308 | 28,636 | 4,201 | 12,116 | 0.09 | 0.35 | 1.73 |
| 11-30 and 12-07 | 0 | 248 | 8,754 (plans) | 0 | n/a | n/a | n/a |
| **total** | 236,156 | 348,657 | 100,666 | 300,044 | **0.17** | **0.72** | 2.32 |

Reading:

- **Mission artefacts are as large as the production code itself.** `kitty-specs/` churn (300k lines) is about 51%
  of production plus test churn.
- **They are written once, not reworked.** Churn ÷ size is 1.05; status JSON and event logs are the only
  multi-edited files.
- **Their weight falls over time:** (DOC+MIS) ÷ (prod+test) went 1.13, 0.80, 0.62, 0.53, 0.35. The December weeks are
  planning-only (First Light).
- **Docs are not growing out of proportion:** DOC ÷ (prod+test) falls from 0.24 to 0.09.
- **Classification:** a process overhead fixed by the spec-kitty workflow, **legitimate by policy**, not proxy-induced.
  This study does not measure whether those 300k lines are ever read; see open questions.

## Three hotspots

### Hotspot A: the mutation-floor gate (ADR-0062). Proxy-induced; E4, with E3 links

1. **The gate is set up (11-05).** `88d467024` sets one mutation convention and a floor per module that fails the
   nightly (#239). In the same week:
   - floors of 85 (`a6b942557`), 70 for `infra.fetch`, then 75 and 90 (`996af2e9a`, 11-06);
   - activations joins (`43ff9706f`), and later profiles-edge, missions-edge, artifacts-edge, pack-validation and
     pack-check;
   - ADR-0062 gets amendments on 11-06 (×2), 11-10 (×2), 11-11, 11-12 (×2), 11-13, 11-17, 11-19 and 11-20: twelve
     in 15 days.
2. **Operational cost (11-11 to 11-13).**
   - `8626feaed` guards PIT's scope and shows margins (#387 to #389, #461).
   - `0e8d32f3e`, `ecd257d95` and `3c80a1e42`: one shard runner, then weekly runs in three shards of 120 minutes,
     because the 90-minute budget failed (ADR text: `:packs` "needs about 93 minutes on one" runner).
   - `e6ec057bc` and research note `mutation-testing-no-report-research-2026-11-13.md` explain why modules produced
     no report.
   - Two landing fixes to floor-group semantics: `4a80e175d` and `b6fd6e1c5`.
3. **The metric reaches production code (11-17, #554).** `7f22495f1`, "the content rules' functions are
   package-private, so PIT mutates them". The body says PIT skipped private methods reached only from static
   initialisers, so production visibility was changed to make the tool see the code. A companion commit,
   `c3a1edd0f`, pins behaviours a narrowed PIT run found untested, which is a legitimate gain.
4. **Material consequence, and the governance response (11-20).** `43a6d70d9`
   `docs(governance): PIT never runs in mission work`. Its body:

   > Mission sessions ran :packs:pitest and :pack-check:pitest locally in implement and review steps (up to 1h21m a
   > run), driven by review briefs, work-package acceptance asking for mutation scores and the open-packs testing
   > directive's "run it on the changed scope under review."

   Follow-ups: `382bb28ef` (two exceptions), `da679232e`, `60557df18` (corrects "5 to about 85 minutes"), and
   `17d5ca261`. The charter amendment of 2026-11-20 bans mutation numbers in briefs, acceptance criteria, NFRs and DoD.
5. **Afterwards.** `ebe6eca72` (11-25, #644) and `50785cdbd`, `1f6be7c6f`, `51d418a6e` (12-01, #686) are more
   sharding work: "eight shards in all".

**Scale.** 60 commits touch the apparatus (`Mutation*.kt`, `mutation-testing.yml`, `pit-targets`, ADR-0062, floor
fixtures, `scripts/ci/mutation_summary.py`), plus 7 changelog entries. 55 subjects mention mutation, PIT or floors.

**Classification: proxy-induced.** A mutation score turned into an acceptance criterion and a per-change ritual in
agent sessions, which spent up to 81 minutes a run, and changed production visibility for the tool's sake.
- **Evidence E4:** the material consequence is stated by the operator in the governance commit.
- **Evidence E3:** messages link the work to the proxy ("so PIT mutates them", "acceptance asking for mutation
  scores").
- **The floor itself is a legitimate guard.** The burden came from using the score as a mission-level target.

### Hotspot B: the ADR-0058 complexity and method-length gate. Proxy-leaning compensatory, low magnitude; E3 and E5

1. **Attempt (11-03 to 11-04).** Mission `ci-sonar-nightly-checkstyle-complexity-01M6HQ46` was squash-merged by
   `e05fb652f`. `6ded98144` documented four live limits and a register that only shrinks.
2. **A compensatory move, caught in review (11-05).** `8088c3196`, `fix(landing): hold the complexity limits until
   the methods are refactored`, removed 156 lines. Its body:

   > ADR-0058 says methods over a limit are refactored before the gate turns on, and get no suppression or baseline
   > entry. This branch parked 14 of them in suppressions.xml instead.

   `06dea72ee` then corrected the guide and changelog: "Neither landed. Say what ships."
3. **Paying down (11-12 to 11-14, #367 and #371).**
   - `a2ec750a8` "split the long test tables and methods below the complexity limits", +138 −34
   - `e488745a0` "bring the slice B helpers and storage code within the ADR-0058 limits", +440 −241
   - `d79b4c93e` and `e9c3d28b7` split test methods, +162 −122 and +84 −40
   - then `6451dc590` turns the gate on (11-12)
4. **A trickle from PRs merging against the gate:**
   - `f7a4f9dcd` "five methods that arrived from main" (11-12)
   - `fcd9eddb2`
   - `e9c3d28b7` "three test methods merged after #541"
   - `b1d73b148`
   - `a332a525d` (#106)
   - `c1065bd52` (#478, "keeping levelled within Checkstyle's complexity")
   - `acb4b140b` (#677, 11-28, "keep SlowUploadTest's drain under the method-length limit")

**Scale.** About 13 commits and about 1.9k lines, more than half of it test-method splitting.

**Classification: mostly legitimate.** The limit was deliberately chosen, a no-suppression policy holds, and the
suppression register is still at 0. There are two proxy-induced elements:
- splitting *test* methods and tables to satisfy a method-length count, with messages that cite the limit rather
  than readability;
- the parked-suppressions shortcut.
- **Evidence E3:** messages tie the edits to the metric.
- **Evidence E5:** the cost recurs across independent PRs (#541, #106, #478, #677).
- **E4 not shown:** no defect, delay or cost beyond the lines changed.

### Hotspot C: parallel sessions colliding on shared files (index files and ADR numbers). Compensatory, then transitional; E4 and E5

1. **Index files.**
   - `docs/changelog/README.md`: 65 edits.
   - `docs/adr/README.md`: 63 edits. The churn ÷ size of these two (7.3 and 7.7) is the highest in the repository.
   - `contracts/charter/CHANGELOG.md`: 44 edits.
   - All of this happened between 10-14 and 11-01. ADR-0047 (`bba2bee8a`, 11-01, "generate the changelog and ADR
     indexes from frontmatter") gives the material consequence:

     > Several cloud sessions open pull requests at once. Whenever one merges, each pull request that edited the same
     > shared file falls into conflict and has to be rebased by hand… #303 and #290 conflicted there.

   - **After 11-01 both READMEs have 0 edits.** The contract CHANGELOG has 8, all release cuts, and change fragments
     moved to `contracts/charter/changes/`.
2. **ADR renumbering.** Eight commits between 10-27 and 11-06, each because a parallel PR took the number first:

   | Commit | Renumber | Files | Lines changed |
   |---|---|---|---|
   | `8361dfff8` | 0036 to 0037 | 21 | 50 |
   | `c0e96d40f` | 0037 to 0038 | 4 | 14 |
   | `ef2ca5735` | 0043 to 0042 | 47 | 220 |
   | `a9e75a8c2` | 0044 to 0045 | 19 | 58 (14 of them production Java) |
   | `84c58cb01` and `a24ca4dea` | to 0058 | 12 | 50 |
   | `70712742e` | to 0062 | 8 | 40 |
   | `2b0e279fe` | to 0063 | 44 | 173 |

   About 155 file-touches and 600 lines changed with zero behaviour. The amplifier is ADR numbers cited in code:
   **495 of 1,039 production Java files hold 1,142 ADR citations** (tests: 295 files and 591 citations; contract
   YAML: 208 files). A renumber therefore edits production Java, tests and fixtures.
3. **Response.** On 10-28 the charter added "an ADR number is chosen when the ADR is written, against main and the
   open PRs". ADR-0047 added a merge queue. There have been no renumbers since 11-06.

**Classification: compensatory** (coordination burden from parallel agent sessions), **then transitional**, since it
was resolved by design. It is not proxy-induced.
- **Evidence E4:** hand rebases and conflicts are documented in ADR-0047.
- **Evidence E5:** 8 independent renumbers and 3 index files.
- **Residual risk:** dense ADR citations in production Javadoc keep a latent fan-out for any future renumber or
  supersession. E1.

## 8. Stable comparators

1. **`scripts/docs/check_docs.py`, the docs gate.**
   - It is 1,614 lines (directory total) and has had 15 commits since 10-14, with churn ÷ size of 1.10.
   - Its set of checks (frontmatter, related, freshness, adr, changelog, terms, orphans, links, plantuml) has not
     changed since day 2. Follow-ups were slug-matching fixes (`ecaea5749`, `5db8fb1e5`, `5c0055af4`) and the
     ADR-0047 index generator.
   - **Why it is stable:** it checks properties (links resolve, frontmatter is present), not counts or scores. It was
     fixed early, and its findings are cheap to satisfy. The steady but small `spelling-words.txt` stream (38
     commits, 324 lines) is the only recurring cost.
2. **`service/profiles/src/main`.**
   - 2,490 lines, 14 commits since 10-27, churn ÷ size of 1.06.
   - For contrast: `packs/src/main` 1.79, `kernel/src/main` 1.43, `activations/src/main` 1.27.
   - **Why it is stable:** a bounded subdomain (agent profiles) whose shape was settled before the 11-10 canonical-model
     ruling, behind ports, so the pack-storage reworks did not reach it.

(Modules created after 11-13, such as routing, pack-doctor and artifacts-edge, also show about 1.0, but that comes
from their age, so they are not used as comparators.)

## Verdict on the research question

| Mechanism | Finding | Class | Evidence |
|---|---|---|---|
| Mutation-score gate driving mission work | 60 commits; 12 ADR amendments; runs up to 81 minutes; visibility changed for PIT; governance ban | proxy-induced | E4 (E3) |
| Complexity and method-length gate | about 13 commits and 1.9k lines; test splitting; 14 parked suppressions caught | mostly legitimate, with proxy-induced parts | E3 and E5 |
| Shared index files and ADR renumbering | 128 index edits and 8 renumbers (about 155 file-touches), resolved by ADR-0047 | compensatory, then transitional | E4 and E5 |
| `(landing)` fold commits | 23.5% of commits, 2.7% of lines, 81% within their own PR; no rise after 11-22 | legitimate review evolution | E1 to E2 |
| Coupling of small changes to tests and docs | median 1 verification and 0 doc files per commit; fixed doc tax of about 1 changelog and 2 ADRs per PR | legitimate, by policy | n/a |
| Repeat rewording of tests and fixtures | 5% of verification edits (9% on hot files) | legitimate (registries) | insufficient evidence of proxy |
| Guard growth | ArchUnit rules per 10k production lines halved; 0 suppressions | legitimate | n/a |
| Example packs and corpus fixtures | churn ÷ size 2.5, from re-pin, vendor and delete cycles | transitional (11-10 and 11-11 rulings) | E2 |
| Mission artefacts | 300k lines churned, written once, falling share | legitimate by policy | not assessed for value |

**Open questions:**
- Whether `kitty-specs` artefacts are read after they are written.
- Whether the per-PR doc tax delays merges: PR timestamps would need the GitHub API, which was not used here.
- What drives the churn in `DomainRepositoryService.java`. Its churn ÷ size of 5.8 is the highest for production
  code; it was not narrated, so its cause is unclassified (insufficient evidence).

## Commands and scripts (all in `/home/user/crime-scene-charter/work/`)

| Script | Purpose | Output |
|---|---|---|
| `cs3_extract.py` | `git log --reverse --no-renames --numstat` to `cs3_commits.jsonl`, with author and committer dates | `cs3_commits.jsonl` |
| `cs3_classify.py` | path categories and the subject parser, shared by the others | n/a |
| `cs3_q1_mix.py` | weekly and per-period commit mix | `cs3_q1.out` |
| `cs3_q1b_landing.py` | size and touch profile of landing commits | printed only |
| `cs3_q1c_groups.py` | per-PR-group landing intensity by period | `cs3_q1c.out` |
| `cs3_q2_churn.py` | churn by category, file and directory | `cs3_q2.out` |
| `cs3_q3_coupling.py` | per-commit coupling | `cs3_q3.out` |
| `cs3_q3b_pr.py` | per-PR-group coupling and landing kinds | `cs3_q3b.out` |
| `cs3_q4_repeat.py` | repeat-edit heuristic | `cs3_q4.out`, `cs3_q4_top.json` |
| `cs3_q5_guards.sh` | guard counts at weekly snapshots, via `git grep` at `git rev-list -1 --before` | `cs3_q5.out` |
| `cs3_q6_pingpong.py` | line-level reversal pairs from `git log -p -U0` | `cs3_q6.out` |
| `cs3_q7_ratio.py` | weekly line ratios | `cs3_q7.out` |

Ad hoc commands used:

```
git log --format='%cI' | sort | uniq -c                  # PR grouping by committer timestamp
git log --format='%ad %h %s' --date=short | grep -iE 'renumber|ADR-0058|mutation|pitest|floor|revert|restore'
git log --no-renames --numstat --format= | awk ...       # versus -M, to size rename inflation
git grep -l -E 'ADR-?0[0-9]{3}' -- 'service/*/src/main/*.java'
git show --shortstat <sha>                               # footprint of each narrated commit
```
