---
title: "Operation Crime Scene: Legacy read against the findings"
description: Each Operation Legacy claim that bears on a Crime Scene finding, with a verdict - corroborates, contradicts, refines or not covered - and what changes in the dossier as a result.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence, legacy]
sidebar:
  order: 1
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Operation Legacy
> is earlier understanding and is not a source of truth here. Verdicts compare
> what Legacy says with what the Crime Scene files say. Nothing was checked
> against the core repository. Read the [limits](./README.md#limits-specific-to-these-pages) first.

# Legacy read against the findings

"Core report", "core addendum" and "synthesis" are the pages of this dossier.
"L0", "L1", "L2", "PLAN", "RC9", "STATUS" and "ADD" are the seven Legacy
reports listed on the [hub](./README.md#the-seven-reports), cited by line.
Quoted words are Legacy's unless a Crime Scene page is named.

**Verdicts.** *Corroborates*: Legacy says the same from its own evidence.
*Contradicts*: the two cannot both be right as worded. *Refines*: Legacy adds
a fact, a limit or a mechanism. *Not covered*: only one side speaks.

## 1. What changes most

1. **The abort defect was observed by Legacy itself, at three baselines.** The
   Crime Scene pages say it was "reproduced once, by Operation Independent
   Lives, in one fixture" and that the commit's survival in the reflog was
   "not shown". Legacy ran it through the real CLI on 30 November, 1 December
   and 7 December and recorded the commit as "on no branch", "not in
   `rev-list --all`", surviving "only in the reflog" (L1 lines 306 to 313; L2
   lines 289 to 302; STATUS lines 436, 536 to 538). All three use one lane and
   one work package (STATUS line 559). **Refines**, and **contradicts** "one
   fixture" as a statement of what evidence exists.
2. **Legacy rates that defect higher.** It calls it "a breach of the charter's
   GA gate (a)", says "D2 must be fixed before rc9" and keeps it as a blocker
   of the release candidate (L2 line 178; STATUS line 62; ADD line 151). The
   core addendum rates the finding U1 "at its high edge" and "not U0". The two
   use different scales. Both are kept.
3. **Legacy describes a wider mechanism.** Its scenario is a containment
   refusal, then an unrelated commit on the target, then `--abort` (STATUS
   line 116). It says the observed commit "landed inside the lane-consolidation
   phase, before this run's own advance" and that the documented residual
   "claims only 'after this run's own advance'": "wider than documented" (L1
   lines 254, 313). The core addendum's review describes a narrow window after
   the run's own advance. **Contradicts** on the width of the window. Neither
   file reconciles the two, and they may be two paths to one defect.
4. **The count of 28 has a source.** The core addendum says it "stays
   unverifiable". L2 line 102 reads "28 fix → defect chains, 22 of them in
   November", from a hand-built table of 28 rows over eight weeks in the
   consolidation and acceptance area (L2 lines 574 to 606). A row is "fix X →
   caused or exposed Y". By the reader's tally 13 rows say "caused", 6
   "exposed", 5 "residual", and the rest are mixed; 15 distinct fixes appear,
   and one fix has 7 rows. So 28 is not 28 defects caused by fixes. Legacy does
   not say it is the figure that was relayed. **Refines**: the count is
   traceable and means less than it seemed.
5. **Four fix-then-red sequences, not one.** L2 line 103: "**4 of 4** large
   November integrity landings produced a nightly red". The core addendum,
   after review, keeps "one clean loop". Legacy counts any nightly red after a
   large landing; of the four, one is bisected and inside consolidation, one
   is outside it, one is test doubles, and the fourth is the addendum's loop,
   in which one of three reds was "a **test-fixture fix**" (L2 lines 20 to
   22, 768). L2 corrects L1 on that point: "**This corrects L1: D3 was not a
   product regression**" (L2 line 20). **Refines**.
6. **Legacy's own reading of the treadmill is narrower than either.** "The
   treadmill pattern holds for one class: 'fix X adds a refusal or teardown
   step, and the refusal's recovery is wrong or untested.' It does not hold
   for data loss." (L2 line 557). Verdict: "Mixed: converging on data-loss
   severity, treadmill-like on operability and complexity" (L2 line 744). On
   7 December: "the remediations themselves are converging; the scope-adding
   merges are not" (STATUS line 160). **Corroborates** the core review's
   direction and names the class.
7. **Core has the same merge bypass that the charter stream found in
   charter.** One pull request "was merged by the operator account with the
   required check `router gate` failing and 0 reviews"; the rulesets require
   no approvals, and bypass is permitted "always" (STATUS lines 52, 903, 925).
   The Crime Scene core stream "found nothing about core's own reviews".
   **Not covered** by Crime Scene; the mechanism is the one in charter I-06.
8. **A release rule and the release history disagree.** Ruling R4 says "no
   waiver" for a red nightly. "The tag-push nightly gate has never passed for
   any 4.0 rc", and each earlier candidate was published by a manual run with
   the nightly check skipped (RC9 lines 31, 724; STATUS lines 254, 305). The
   Crime Scene matrix describes R4 as blocking and records no waiver path. R4
   dates from 29 November, after the last candidate, so both hold. **Not
   covered** by Crime Scene.
9. **Signing in core.** "No ruleset has a `required_signatures` rule", no
   governance text requires signing, and the commits of three pull requests
   were unsigned before and after landing (STATUS lines 929 to 941).
   **Corroborates** the core report's E0: no signing gate. Legacy also reads in
   code that "CLI commits force `commit.gpgsign=false` on some paths and honour
   it on others" (STATUS lines 180, 1248), with an open issue for it.
   **Corroborates**, as observed code, the mechanism that the participant and
   the charter addendum each name. It reports no re-signing rework.

## 2. Claims that bear on a finding

| Legacy claim | Finding | Verdict | Note |
|---|---|---|---|
| The spawn count went to 834 against 500 after one merge; reproduced red (STATUS lines 49, 477, 557) | Core E-3 | Corroborates | Attribution to that merge is reported from a triage comment |
| "The #7689 spawn ceiling was never raised. Three breaches… each fixed by saving reads" (L2 line 725); "Do not raise the ceiling: under the earlier policy, budget regressions are fixed, not waived" (STATUS line 325); "The ceiling stays at 500" (ADD line 213, marked proposed) | Core E-3; option 1 | Corroborates "never raised". **Runs against the direction of option 1**, which is documented headroom | See [the plan page](./legacy-release-plan.md#3-what-the-findings-change-about-the-plan) |
| The ceiling is "A budget, not a user guarantee", classed as an obligation "arising solely from incidental implementation complexity" (L2 lines 638, 646) | Core E-3 class | Refines | Core review: "a deliberate proxy whose margin is being eroded by genuine new guard reads". Legacy says the new spawns came from a scope-adding merge, not guard work (STATUS line 478) |
| Three nightly-red issues after that merge are "Stale test fakes and a mypy gate setting", "Test infrastructure only; no product change" (STATUS line 125; ADD line 212) | Core E-4, review R4 | Contradicts in part | Core review R4: one of the three "partly caught a real product defect". Both kept |
| "PR CI missed all of these, because they live in out-of-matrix directories" (STATUS line 485); "Most of these reds are real defects that per-PR CI cannot see" (L0 line 475) | Agreement 4 in the synthesis | Corroborates | — |
| Of ten nightly failure classes in eight runs: 4 product corrections, 1 known reproduction, 4 test infrastructure, 1 environment. "The test-infra class is mostly test doubles drifting behind product code" (L0 lines 92 to 96, 475 to 476) | Core E-4 | Corroborates, with earlier instances | 4 of 10 needed a product fix |
| Two more things blocked the nightly on 7 December: 30 advisories in a locked dependency, and a newer events library installed by the nightly without a code change (STATUS lines 61, 126, 861) | "The release waits on a green nightly" | Not covered | The synthesis names only the spawn ceiling and one unexamined issue |
| Nightly-red issues were "closed **at merge**, not on a green run" (L0 line 100); two were closed "on green shards inside red run #117" (PLAN line 45) | Core addendum N2, R2-3 | Refines | A second closure route beside the automatic one |
| Cause was recorded for specific reds, five of them by bisection (L2 lines 578 to 584) | Core addendum N2 | Contradicts the addendum's body; corroborates its review | The review's wording, "optional and inconsistent", stands |
| The data-loss fix landed with two residuals open, and "No nightly test exercises" three of the fixed incidents, "so their closure rests on PR tests" (PLAN line 420; STATUS lines 447 to 448) | Core E-9; addendum N3 | Corroborates | The two residuals are listed as known limitations awaiting acknowledgement |
| The fix tests had been run on 30 November: 144, 14 and 62 passed (L1 lines 262, 271, 376) | "Nobody ran the tests of these fixes", settled by the addendum at its head | Refines | They had been run at an earlier head |
| The first defect of the pair: a refusal that "cannot be cleared by either remedy it names"; a working sequence exists and is not printed (L1 line 295; STATUS line 435) | "Unverifiable as stated" in the addendum | Refines | Legacy holds the scenario. Still unresolved at 17:40 UTC on 7 December (ADD line 152) |
| "Recovery text that no test executes… The printed remedy is a string assertion at most" (L2 line 764) | The refusal-without-working-repair class | Refines | A named mechanism |
| One incident "Partially resolved": the printed remedy "still fails (rc 128)" (STATUS line 119) | Core addendum: that incident "fixed" | Contradicts at Legacy's baselines | The Crime Scene head is an hour later; whether the open fix merged in between is in neither |
| The sequence behind core #8009 is the default path; red-first "2 failed", then fixed and merged (STATUS lines 609, 652; ADD line 16) | Core addendum row 2 | Corroborates | Legacy records the ruling as the operator's in one place and the Architect's in another |
| The shared guard "asks only one question: would unique content be lost?… It **never considers** live consumers"; bookkeeping references are "deleted through an unchecked" call (L2 lines 28 to 31) | "Removal decides alone" | Corroborates | The two files name different source paths for the guard |
| "11 retire-while-required cases were found: 5 confirmed on both sides, 6 inferred" (L2 line 32) | Compensatory accumulation in removal, E3, n = 2 | Refines | Different measures: unresolved conflicts against exceptions added |
| The fix for #8009 adds two reason codes and retained artefacts; `main` "over-retains by design" (STATUS lines 594, 813) | Compensatory accumulation | Refines | A fix that adds things to keep and steps to take |
| The archive-freeze gate is "CI-only, not local consolidate" and "does not protect consumer repositories"; it has a list of operator-sanctioned exceptions (L0 lines 175, 401; STATUS lines 867, 1039) | Core E-11 | Corroborates the catch; refines the reach | The gate that caught the real defect is local to core's own repository |
| After the fix, another Mission's other files "all land unjudged"; the gate "judges only 2 files at the repository root" (L1 lines 24, 45) | Addendum N3 | Corroborates | The "status files only" scope "is not an operator ruling" (RC9 line 27) |
| Consolidation source "22.5k to 38.6k lines (+71%)" in eight weeks (L2 line 128) | Synthesis section 5 | Corroborates the end figure | Start dates differ |
| The agent-facing governance file "grew from 88.8 kB to 135.6 kB" from 6 October (L2 line 619) | Core E-10 | Corroborates | Adds a data point |
| That file is wrong in places: it says a workflow is absent that is present; the charter names the wrong candidate (L0 lines 47 to 50) | Core E-10 measures size only | Not covered | Accuracy of governance text |
| Red and green checked by state, by copying a test onto the earlier commit (STATUS line 652; L1 line 286). But one fix's tests "are red-first only at import, so that red proves nothing about behaviour" (L1 line 46) | Option 4; synthesis section 7.2 | Corroborates feasibility; refines | A red by state can still be an empty red |
| Tests fail at collection on a private name (L1 lines 389, 462) | Core E-7 | Corroborates by instance | No prevalence claim in Legacy |
| A text pin removed a deletion hint from a prototype's output, leaving references that "have no deleter" (RC9 lines 245 to 253) | Core E-5; synthesis O8 | Corroborates by instance | A third case of a text check shaping correct output |
| A suite "selected 0 tests in the latest nightly, so its green carries no information" (L1 line 152) | The central question | Not covered | A green check with nothing behind it, in core |
| A version-string equality check fails four tests while "every golden file is byte-identical" (RC9 lines 26, 378) | Form-sensitive checks | Corroborates | Routed to an operator decision |
| "A green nightly alone does not show fitness" (L0 line 288); "Not sufficient on its own: an issue closure, a mocked test… or a green PR check" (L1 line 14) | The commission's rule | Not covered | Legacy set itself the standard the commission asks about |
| Legacy cites the architecture recovery assessment as "Prior evidence" (L0 line 79) | Core report: that assessment is "possibly the 'Legacy' or 'Excavation' work" | Contradicts "possibly Legacy" | They are separate; Legacy is later |

**Where Legacy is silent.** L0 to L2 and the two plans say nothing on
private-name prevalence, the count of architectural gates, shrink-only
baselines, lexical gates as a class, the coverage gate, the complexity limit,
red-first commit order, commit trailers or the size of the pinning inventory.
Those findings stand as the core stream reported them.

## 3. The relayed findings, checked

The Independent Lives dossier holds a
[paraphrase of these reports](../../independent-lives/relayed-release-assurance-findings.md),
relayed by their writer, which no reader could check. One reader compared it
with the two reports of 7 December.

- **Faithful** where both speak: the baselines, the data-loss incident, both
  recovery defects, the fixture-only red, the shared guard that asks one
  question, the retire-while-required list in outline, the mixed verdict on
  the treadmill.
- **Out of date** in two places. The relay says its writer had not looked at
  `main` after 1 December and had not investigated #8009. The reports of
  7 December do both.
- **Not in those two reports**, so not checked there: the count of 28 and the
  other counts. The 28 is in L2 (section 1, item 4).

## 4. What this changes in the dossier

The research files are kept as written. The changes below are made in the
[synthesis](../00-synthesis.md) and listed in the
[corrections register](../corrections.md#4-after-the-operation-legacy-reports).

| Statement in the dossier | With Legacy beside it |
|---|---|
| The Legacy reports "were not available to anyone in this operation" | Seven are now read, at second hand. Excavation is still unavailable |
| The abort defect was "reproduced once… in one fixture"; reflog survival "not shown" | Observed by Legacy at three baselines through the real CLI; reflog-only state observed; one lane and one work package each time. Not shown at the Crime Scene head by anyone |
| The window is narrow | Legacy describes a wider one. Unreconciled |
| "No open issue tracks" the defect | Legacy tracked it as an item of its remediation batch, with an executed prototype, not landed by 17:40 UTC on 7 December |
| The count of 28 is unverifiable | Traceable to a table; it counts rows of four kinds |
| One clean fix-to-red-to-repair loop | Legacy lists four fix-then-red sequences of unequal kinds |
| The core stream found nothing about core's own reviews | Legacy records no reviews, no required approvals and one bypass of a required check |
| Whether signing rework happened in core stays open | Still open. Legacy confirms no rule and unsigned commits, and reads in code that the CLI disables signing on some paths |
| "The first defect" is unverifiable as stated | Legacy holds the scenario |
| The architecture recovery assessment is possibly Legacy | It is not |
