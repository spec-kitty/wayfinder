---
title: "Operation Independent Lives: corrections after review"
description: What was corrected in the reports and the synthesis after the independent adversarial review, with the source of each correction and the Core lines it was checked against.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence, review]
sidebar:
  order: 11
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The record of what
> was corrected after the independent adversarial review. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

# Operation Independent Lives: corrections after review

## Method

The [independent review](./adversarial-review.md) checked the draft synthesis
and the reports beneath it against Core at `831a3271`. The
[evidence register](./evidence-register.md#7-differences-between-reports-noticed-while-compiling)
had already listed the places where the reports differ.

- **The reports are kept as written.** The rule for research is that a
  finished record is not revised: "Where one is known to overstate, a note on
  it says so; the text stays" ([research index](../README.md)). Each affected
  report now carries a note under its warning, headed "Corrections after
  independent review", and the sentence "*Corrected: see the note at the top
  of this page.*" at each statement the note lists. The original words stay.
- **The synthesis is revised in place.** It was a draft when reviewed.
- **Each correction was checked in Core** at `831a3271` before it was written.
  The tables give the lines. Nothing was run; what could not be checked is
  listed [at the end](#what-could-not-be-checked).
- **Two edits were made in place** because they are not findings: a local
  scratch path was shortened to `<scratchpad>/` in the
  [common brief](./researcher-common-brief.md) and in
  [WP1b](./wp1b-incidents-8009-7300.md) finding 9, and the brief gained one
  line on the branch name.

This page adds no finding. Paths below are under `src/specify_cli/` in Core
unless they begin with `docs/` or `tests/`.

## The synthesis

The synthesis was revised in place against every finding of the review. Its
text before the revision is the version committed at `fa21e0e`.

| Review finding | What the draft said | What the revision says |
|---|---|---|
| M1 | Only one check asks whether something live still needs the thing; labelled as established by observation | Core has several holds about current use or need. No check asks about a dependent lane or a pending operation, except one predicate for a cancelled lane, called from accept's cleanup and from consolidate's refusal. Read at the baseline, not run; the general form stays an interpretation |
| M2 | One missing responsibility; conflation at one seam; headline answers without labels or citations | Four candidate missing responsibilities and five candidate sites of conflation, each labelled and cited, none settled |
| M3 | Implementation defects are the larger share of the cases; the hypothesis explains 3 of 16 rows | No share is claimed. Rows are grouped by the reporting researchers' classes. The result for the hypothesis is stated by family of incidents, with a note on how the rows are cut |
| M4 | Core fails closed in every reported case except #7300 and the second recovery defect | #7300, #7887 and #7940 did not fail closed; the others refused, the second recovery defect exits unsuccessfully while saying nothing is lost, and some are not known |
| M5 | #8009 as a missing recorded fact of how a Mission lands | Two readings. Acceptance already computes whether lanes remain for consolidate to land and uses it only to word its instructions; the cleanup runs regardless. The second reading is better supported by the code read. Neither is established, and #8009 was not run |
| M6 | Recommendations led with the need question and proposed exchanges for it | Three groups: verification first, then questions for the Architect, then candidates for elaboration that depend on those answers. No exchange about continued need is proposed. The ownership-boundary case and the races between writers have their own implications and recommendations |
| Minors 1 to 10, nits | Several labels, statuses and attributions | Corrected as the review asked; relayed counts carry a "relayed" marker of their own |
| Contradictions (a) to (h) | Mostly handled silently | A subsection states each one and how it stands, citing the review |

One correction to the review itself: it cites the changelog fragment
`7887.fixed.md` for the words about a squash landing at exit 0. Those words
are in `7929.fixed.md`. The synthesis cites the right file; the review is
kept as written.

## WP1a

Report: [WP1a](./wp1a-incidents-7931-7881.md).

| Finding | What it said | What the evidence shows | Source of the correction |
|---|---|---|---|
| 11 | The commission's phrase "subsequent operational qualification" covers #7936 | The reading is the report's own. No source confirms it | Review, gaps against the commission (WP1). Not a code matter |
| 23 | Commit `538f41cf` is of 2026-11-30 | Author date 2026-11-30, committer date 2026-12-01. WP1b 7 and WP5 row 7 give 2026-12-01 for the merge of pull request #7959. The statements do not conflict | Register, row "Date of `538f41cf`". `git show -s 538f41cf` |
| A limit, no finding | Not applicable | The "intended operational workflow" is thin for #7881 | Review, gaps against the commission (WP1) |

## WP1b

Report: [WP1b](./wp1b-incidents-8009-7300.md).

| Finding | What it said | What the evidence shows | Source of the correction |
|---|---|---|---|
| 4 | Pull request #7932 "merged as `44205daa`" | `44205daa` has one parent and is a documentation commit touching two files. It is not a merge commit | Review, nit 1. `git show -s 44205daa` |
| 9 | The probes are in a scratch directory on the research machine | The path is shortened in place. The scripts and outputs are kept in `probes/wp1b/` | Review, public suitability |
| 17, 21 | The commit was listed by `git fsck --unreachable --no-reflogs`; the branch reflog showed it; it was "reachable only through the reflog" | Neither kept script runs `fsck` or reads a reflog. The kept outputs show that no ref contains the commit and that the object exists | Review, probes. `probes/wp1b/probe_d1d2.py:30-31`; `probes/wp1b/out/s4.txt:78` |
| 18, 21, table G row "D2" | The guide's sentence on `--abort` is a stated guarantee that was violated | Arguable. The guide protects a commit added "since then"; the probe's commit sat beneath the recorded tip. Core documents a same-phase foreign-commit residual | Review, minor 2. `docs/guides/how-to/recovery/recover-from-interrupted-merge.md:285`; `consolidation/rollback.py:66-70`; `docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md:4, 239-241` (Accepted) |
| 33 | "What was missing is a recorded fact (how this Mission lands)" | Not confirmed. Core computes a judgement on how the Mission lands and uses it for the wording of the instructions only. The cleanup then runs unconditionally | Review, M5. `acceptance/__init__.py:2323-2365, 2412-2422, 2425-2426` |
| 34, first row; 35 | The hold is checked "for accept and consolidate"; it is "wired into two of the five callers" | One removal caller supplies it: accept's pull-request-mode cleanup. The other call site is a refusal in consolidate's claim | Review, (f) and check 2; register, row "Where the cancelled-dependency hold is wired". `consolidation/reconciliation_kernel.py:212-227`; `acceptance/__init__.py:2297`; `consolidation/reconciliation_canceled.py:748` |
| 35 | Every retirement check is a preservation check; the hold is "the only need check found" | Other checks concern current use or need. Consolidate keeps every lane after a coordination teardown refusal. The prune keeps a Mission-owned lane unless the Mission is released, and while a consolidation record is active. Obligation O2 is a live-process check. What holds: no check asks about dependent lanes or pending operations, except the one predicate | Review, M1. `consolidation/lane_cleanup.py:342-360`; `consolidation/phase_teardown.py:1459-1463`; `workspace/landed_worktrees.py:451-452, 485-510`; `docs/adr/4.x/2026-11-06-1-a-destructive-git-operation-discharges-named-proof-obligations.md:58` |
| 35 | "WP1a reached the same view independently" | WP1b had read WP1a (its own sources table) | Review, (a). Not a code matter |
| Counterevidence | "In every case here except "D2" the outcome of a defect was a refusal" | #7300 itself was a loss at exit 0, as finding 1 reports | Review, M4; register, row "Which cases did not fail closed". `tests/terminus/test_7300_pre_landing_foreign_commit.py:132` |

## WP2

Report: [WP2](./wp2-semantic-distinctions.md). The review found no statement in
it wrong. The note records limits of coverage.

| Finding | What it said | What the evidence shows | Source of the correction |
|---|---|---|---|
| Scope | Wayfinder was read on branch `research/independent-lives` | An earlier name of the working branch, which later became `cartography/domain-architecture` | Review, nit 6; register, row "Wayfinder branch read" |
| 6.1 | Quotes the direction on commissioning | Commissioning is not studied in any finding | Review, gaps against the commission (WP2) |
| 6.3, 6.4 | Refusal of assigned work, by illustration | The illustrations are unsourced, and nobody was asked to look for a declining mechanism in Core | Review, gaps against the commission (WP2) |
| Whole report | Not applicable | Recovery semantics are thin. No external source was consulted | Review, gaps against the commission (WP2) |

## WP3

Report: [WP3](./wp3-capabilities-and-guarantees.md).

| Finding | What it said | What the evidence shows | Source of the correction |
|---|---|---|---|
| B6 | Integration "Fails closed in every reported case except the original #7300 and "D2"" | #7887 "landed at exit 0" having rewritten another Mission's status record. In #7940 "the envelope reported success" | Review, M4. `docs/changelog/unreleased/7887.fixed.md`; `docs/changelog/unreleased/7940-orchestrator-consolidate-moved-mission-branch.fixed.md` |
| 9; table E row #8009 | The counter-reading that what was missing is "a recorded fact (how this Mission lands)" | Not confirmed, as for WP1b 33 | Review, M5. `acceptance/__init__.py:2323-2365, 2412-2426` |
| 20 | The #7881 predicate was "used by about eight consumers and missing from a ninth" | WP1a 25 says one consumer "out of about ten" and names eight modules. Eleven modules besides the defining one name the predicate at the baseline | Register, row "Consumers of the cancelled-lane predicate". Search for `lane_fully_canceled` under `src/` |
| 24, 30, B9 | Every retirement check is a preservation check "with one exception"; need is asked in one case only | As for WP1b 35. The reading of the predicate's two call sites in finding 24 is right | Review, M1 and (f). Lines as for WP1b 35 |
| 24, 30 | Two incidents "passed through that gap" or "followed", as observation | A causal reading. #8009 was verified by reading only and never run | Review, minor 1 and check 4. `acceptance/__init__.py:2296-2306` |
| 28 | In "D2" a commit is "left reachable only from the reflog" | Not evidenced by the kept artefacts, as for WP1b 17 | Review, probes |
| Table E row #7881 | "The absent branch was never created" | WP1a 8 calls that the likelier cause and leaves it "unresolved" | Review, minor 4 and (d); register, row "Why the lane branch was missing in #7881". Not settled by the code |
| 32 | "Of sixteen rows", "yes" for three | The count depends on how rows were cut: #7931 is two rows; #7954 with #7955, and #7887 with #7929 and #7930, are one row each | Review, M3. Read from the table itself |
| 33; table E row "D2" | The guarantee of "D2" was stated before the incident and violated | Arguable, as for WP1b 18 | Review, minor 2. Lines as for WP1b 18 |
| Counterevidence | Re-read "the changelog fragments for #7887, #7929 and #7930" | The sources table lists two. Core has no fragment named for #7930; #7930 is named inside `7929.fixed.md` | Listing of `docs/changelog/unreleased/` |

## WP4

Report: [WP4](./wp4-scenarios-and-counterexamples.md).

| Finding | What it said | What the evidence shows | Source of the correction |
|---|---|---|---|
| Scenario 2 | Retirement happened "once, wrongly, at acceptance", by "formerly also `accept`"; "The conflation observed was in one cleanup path, now changed" | The change was for a cancelled lane that a live lane depends on. By reading, accept's pull-request-mode cleanup still removes approved lanes, which a later consolidation needs (#8009). WP4 did not read #8009. Not run by anyone | Review, (g) and check 4. `acceptance/__init__.py:2296-2306`; `consolidation/reconciliation_claim.py:465-471` |
| Sources table | Wayfinder branch `research/independent-lives` | An earlier name of the working branch | Review, nit 6; register, row "Wayfinder branch read" |

## WP5

Report: [WP5](./wp5-causal-investigation.md).

| Finding | What it said | What the evidence shows | Source of the correction |
|---|---|---|---|
| Link L1 | #8009 is the second demonstrated instance, on a summarised page | By reading, the cleanup does remove approved lanes at the baseline. The sequence was not run | Review, minor 1 and check 4. `acceptance/__init__.py:2296-2306` |
| Link L2 | "All but #7300 failed closed" | True of the four cases the cell names. Not true of #7887 and #7940, which are in the report's own table | Review, M4; register, row "Which cases did not fail closed". Changelog fragments as for WP3 B6 |
| 11 | WP1a and the relayed findings "reach a similar formulation independently" | WP5 had read both (its own sources table) | Review, (a). Not a code matter |
| Row 8; limits | The worsening of the second recovery defect by the #7956 fix "appears only in the relayed findings" | WP1b 17 to 21 later reproduced it by probe, with a counterfactual. WP5 did not read WP1b | Register, row "Whether "D2" has been verified". `consolidation/phase_teardown.py:1173-1184`; `probes/wp1b/out/s4.txt`, `s6.txt` |
| Sources table | Lists the commits read | Five commits cited in findings are absent: `a1163f93`, `48a19ccb`, `c9c5a138`, `8fbf3d69`, `9b55c6a6`. All exist in Core's history | `git show -s` of each |

## WP6

Report: [WP6](./wp6-existing-realisations.md).

| Finding | What it said | What the evidence shows | Source of the correction |
|---|---|---|---|
| M19; 5.5 | The prune is "judged on landing proof, not on Mission status" | Two stages. Mission status gates eligibility: pull-request-mode acceptance or `merged_at` releases the lane, with no active consolidation record and no declared retention. The landing proof then applies | Review, check 11 and (e); register, row "What the prune judges by". `workspace/landed_worktrees.py:451-452, 485-510` |
| 4.1 | Quotes the changelog, as observation, that accept's cleanup was "deleting its branch and lane-tip ref" | The terminal hook normally clears the lane-tip reference once every work package of the lane is terminal. Accept's cleanup clears it only after a branch delete, as a residual path | Review, (c); register, row "Who removed the lane-tip reference in #7931". `lanes/claim_base.py:132-180, 199`; `consolidation/lane_cleanup.py:558`; `tests/integration/test_accept_consolidate_canceled_lane_7881.py:17-19` |
| 5.1 | Two call sites of the reverse-dependency query | Three. The third is informational. None gates a removal | Review, nit 2 and check 6. `cli/commands/agent/tasks.py:1671`; `cli/commands/agent/tasks_dependency_graph.py:77`; `cli/commands/agent/workflow_executor.py:2208` |
| 7.3 | Whether consolidate later reads a lane the cleanup removed was not verified | By reading, it does: only held lanes are set aside, and the claim refuses a missing approved lane. Not run | Review, checks 4 and 13; register, row "Status of #8009 at the baseline". `acceptance/__init__.py:2296-2306`; `consolidation/reconciliation_claim.py:465-471` |
| Sources table | ADR statuses not stated for several records | See the table below | Review, check 5 and minor 1 |

ADR header status in Core at `831a3271`, line 4 of each file:

| ADR | Header status | Note |
|---|---|---|
| `docs/adr/3.x/2026-04-03-1-execution-lanes-own-worktrees-and-mission-branches.md` | Accepted | Its amendment of 2026-11-06 is "Proposed (2026-11-06)" (line 221) |
| `docs/adr/3.x/2026-04-03-2-review-approval-and-integration-completion-are-distinct.md` | Superseded | A note of 2026-04-06 says the core decision "remains in force" and one section is superseded (line 11) |
| `docs/adr/3.x/2026-04-03-3-feature-acceptance-runs-on-the-integrated-mission-branch.md` | Accepted | |
| `docs/adr/3.x/2026-07-23-2-post-consolidation-deferral-and-external-enforcement.md` | Accepted | |
| `docs/adr/4.x/2026-11-06-5-gates-over-worktree-less-coordination.md` | Proposed | "Proposed (2026-11-06)" (line 13) |
| `docs/adr/4.x/2026-11-06-6-committed-ledger-is-the-coordination-blob.md` | Proposed | "Proposed (2026-11-06)" (line 13) |
| `docs/adr/4.x/2026-11-08-2-work-package-windows-are-recorded-at-the-opening-transition.md` | Accepted | "Accepted (2026-11-10)" (line 13) |

## Contradictions between reports and how they stand

The letters are the review's.

| | Subject | How it stands |
|---|---|---|
| (a) | Whether the reports reached the narrower account independently | Settled by the reports' own source lists, not by code. WP1b had read WP1a. WP5 had read WP1a and the relayed findings. The word "independently" in WP1b 35 and WP5 11 is corrected by note |
| (b) | #7300 against the hypothesis | Left open. WP1b 29 and WP5 15 read it as a race; the relayed findings count it as support. The code does not decide between readings |
| (c) | Who cleared the lane-tip reference in #7931 | Settled by the code, for WP1a 16, WP5 row 13 and the relayed findings. The terminal hook normally clears it (`lanes/claim_base.py:132-180`). Accept's cleanup clears it only after a branch delete (`consolidation/lane_cleanup.py:558`). WP6 4.1 is corrected by note |
| (d) | Why the lane branch was missing in #7881 | Left open. WP1a 8 calls "never created" the likelier cause and leaves it unresolved. The flat statement in WP3's table is corrected by note |
| (e) | What the prune judges by | Settled by the code, for WP1b 27. Two stages: Mission status, then the landing proof (`workspace/landed_worktrees.py:451-452, 485-510`). WP6 M19 and 5.5 are corrected by note |
| (f) | Where the cancelled-dependency hold is wired | Settled by the code, for WP3 24 and WP6 5.2. One removal caller and one refusal (`consolidation/reconciliation_kernel.py:212-227`; `acceptance/__init__.py:2297`; `consolidation/reconciliation_canceled.py:748`). WP1b 35 and its table row are corrected by note |
| (g) | WP4's "one cleanup path, now changed" | Settled by reading the code, against WP4. The coupling is current for approved lanes (`acceptance/__init__.py:2296-2306`). Not run. WP4 scenario 2 is corrected by note |
| (h) | One regression in WP5 against 28 chains in the relayed findings | Left open. The relayed count cannot be recounted, and its writer calls it an upper bound of citations |

## Not corrected

Items in the review or the register that received no note on a report, with the
reason.

- **Review M2, M3 (the "larger share" sentence), M6; minors 3, 5, 6, 7, 8, 9
  and 10; nits 3, 4 and 5; the sections on bias and on historical against
  current.** These concern statements of the synthesis. See
  [the synthesis](#the-synthesis). Of M3, only the row-cutting of WP3's table
  bears on a report, and it is noted there.
- **Review, gaps against the commission, for WP3, WP4 and WP6.** No evidence on
  fulfilment; nine of eleven scenarios constructed; nothing run. Each report
  already says so in its own limits.
- **Review minor 7, the leads the coordinating session gave.** WP1b says in
  findings 15, 21 and 26 that it was given leads. Nothing in the report is
  wrong.
- **Review, public suitability: temporary-directory paths in the probe
  outputs.** The probe files are kept as produced and were outside the files
  this pass could change.
- **Register, "Lines of the eight obligations in ADR 2026-11-06-1".** The table
  header is at lines 55-56 and rows O1 to O8 at 57-64. The three ranges given
  (55-66, 53-66, 55-64) all contain the table. No statement depends on the
  difference.
- **Register, "Tests for #7300".** WP1b 14 says four tests; the file has four
  test functions at the baseline. The relayed "Seven tests" refers to another
  revision and cannot be checked.
- **Register, "Commits of the #7300 fix", "What fixed #7881, and when", "What
  led into "D2"", "Cause of #7300 against the hypothesis", "Classification of
  #7887 and its follow-ups", "Amendment headings in the landing ADRs".** One
  side of each is the relayed findings, which no reader can check. Both sides
  stand as the register gives them.
- **Register, "Strict `xfail` residuals", "Whether `accept --mode pr` tears
  lanes down", "Whether two work packages with a dependency share a lane",
  "Core's retrospectives on whether fixes compound".** Each is a conflict
  between Core's own sources that the report concerned already reports as a
  conflict.
- **Register, "Contribution and evidence" and "Selection among valid
  contributions".** Disagreements of interpretation between WP2 and WP4. WP3
  records that they stand.
- **Register, "The label "D2"".** A clash of labels, not of facts.
- **WP1a 14.** It reports, from a summarised page, that accept deleted the
  lane-tip reference. WP1a 16 already qualifies it, and the code bears 16 out.

## What could not be checked

- The probes were read, not run again. The outputs in `probes/wp1b/out/` were
  taken as produced.
- The sequence of #8009 (accept in pull-request mode, then consolidate, with an
  approved lane) was not run. Every statement about it rests on reading.
- Issue and pull-request pages were not read again. Statements the reports
  mark "page (summarised)" remain as the reports give them.
- Nothing in the relayed findings can be checked.
- Whether the pushed pull-request head carries the approved lanes' tips in a
  real Mission, which #8009 needs, was not verified by anyone (review, minor 3).
