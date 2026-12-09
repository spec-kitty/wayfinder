---
title: "Operation Crime Scene: independent review of the charter report"
description: The independent reviewer's report on the charter round-1 report, checked against GitHub and the history.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 36
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The independent review of the charter round-1 report. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with 1 marked change.** The text below is the
> researcher's file `work/review.md` (sha256 `76d224792c50` before these changes). A personal name, login or account id is replaced by "[the maintainer account]", "[the maintainer]" or "one user account"; nothing else in those sentences is changed.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.
>
> Settings of `spec-kitty-charter` described below (branch protection, merge bypass, dependency verification) are as observed on 8 December 2026; check current settings.

# Independent adversarial review of `crime-scene-charter-report.md`

Reviewer: independent agent, 2026-12-08. Read-only: `gh api` GET calls and local `git` reads only. Nothing was
written to GitHub or to the repository. Line numbers refer to the report as it stands (400 lines).

Verdict: the report is careful about motive in its method statement. It mostly gives denominators, and its
"assurance is mostly real" conclusion holds. Its weakest parts are the two U0 flags (§7), several test classifications
(§3), causal readings of before-and-after drops (§5), and three recommendations that would weaken guarantees (§8).
GitHub data also shows things it missed (§9).

---

## 7. Urgency of the two U0 flags (verified on GitHub first, because they carry the most weight)

### F1 / I-06: "the required gate can always be bypassed by the merging account, and was" (l.98-99, l.289: E3, **U0**)

Verified:

- Ruleset 24998670 (`updated_at` 2026-11-01T21:27): required check `gate` (integration 15368), 0 approvals,
  `require_code_owner_review: true`, one bypass actor (one user account) with `bypass_mode: always`. **Confirmed.**
- PR #258: merged 07:38:26Z. Its CI gate run (attempt 1) started at 07:37:38, Spellcheck failed at 07:38:25 (1 s
  before the merge), and `gate` ran at 07:40:47 and failed. PR #257: merged 07:41:13Z, Spellcheck failed at 07:40:56,
  and `gate` failed at 07:41:24. The report's wording ("merged before their gate completed, which then failed") is
  **accurate**. `cs4-incidents.md` l.16 ("merged with `gate = failure`") is not: no gate result existed at the merge.
  In both cases the failing component was cspell on a docs change.
- PR #446, #491, #498: no `gate` check-run on the head SHA. **Confirmed.** The causes differ:
  - #446's CI gate run concluded `failure`, but every job that ran succeeded (Service verify/jar/rehearsal, docs). The
    `gate` job itself never ran, which points to a workflow-level fault.
  - #491 and #498 had CI runs created at 20:21Z that never started (no jobs). They stayed queued and were `cancelled`
    on 11-15. The PRs merged 25 minutes after the runs were created.
  - So none of the three overrode a red result. Each overrode a gate that produced **no result** (CI infrastructure).
- The rule-suite log (`/rulesets/rule-suites`) confirms `result: bypass` with "Required status check "gate" is
  expected" at exactly 2026-11-09T18:40:42 (#446), 11-11T20:46:12 (#491) and 20:46:37 (#498). It also shows
  **one bypass the report missed: PR #544** (11-13T05:59:09). That PR merged in the same second its gate run started,
  and the gate went green 14 s later.

Objections:

1. **The report under-counts the recurrence and overstates the severity.**
   - Comparing `gate` completion with `merged_at` for all 271 merged PRs (`cr/*.json`, with `run_attempt` = 1
     checked through the Actions API) finds 11 PRs merged before any green gate: #248, #249, #253, #256, #257, #258,
     #265, #290, #296, #364 and #544. A further 3 had no gate run: #446, #491 and #498.
   - That makes 14 of the about 243 PRs merged since ADR-0023 (10-22). Only 2 of the 14 ended red: #257 and #258,
     both docs spellcheck.
   - **No bypass is recorded after 11-13.** The rule-suite log has 138 pushes to `main` from 11-08 on, with 4 bypasses.
     All 90 PRs merged since 11-13 had a green gate before their merge.
2. Whether `gate` was required before 11-01 cannot be verified: the ruleset was edited on 11-01, and rule-suite
   retention starts at about 11-08. The 10-27..10-31 cases may not have needed a bypass at all. The report should say
   this.
3. **Legitimate constraints are missing from the report.**
   - Every PR is authored and merged by this one account, and agents act through it (cs4 l.16). A bypass for that
     account is the operating model, not a privilege held by one person among several.
   - The no-gate cases were CI outages or stalls.
   - Operator discretion over an always-bypass is a deliberate repository setting.
4. **No doctrine text claims "every merge passed the gate".** `git grep` finds none. ADR-0023 and `contributing.md` say
   "the one required check", and that is true. The qualification concern is therefore about how a reader would
   interpret that wording, and the report reads it the strong way.

**Correction:** F1 becomes **E4** (recurrent, 14 merges, 10-27..11-13) and **U2**, the urgency for "qualify the
documented control". It is no longer U0. Add the counts above, the infrastructure causes and #544. Add "none since
11-13 (90 merges)". Restate "consequence on `main` not shown" as: "2 of 14 ended red, both docs spellcheck."

### F2 / I-07: "the gate once went green while a group was skipped (#579). Its retroactive re-check was never evidenced" (l.100, l.290: E4, **U0**)

Verified: #579 (P1, `follow-up`) was filed by the project itself on 11-15 and closed on 11-17 by PR #589, which adds a
guard test (`scripts/ci/test_change_detectors.py`) that "ran red on the old detectors". Done-when item 3 is unticked.
**Confirmed.**

Objections:

1. **The residual risk has been retired by later runs.**
   - `check_docs.py` and cspell run over the whole tree, not over the diff (`docs-cleanliness.yml` l.70-143).
   - Every docs-group run since 11-17 has re-checked everything a skipped run could have missed. At the baseline SHA
     `174a072`, Docs checks, Spellcheck and Markdown lint are all `success`.
   - `verifyAll` is likewise whole-build.
   - What remains of item 3 is paperwork, not unknown exposure.
2. This was self-detected, fixed within 2 days with a guard test, and filed honestly. It is the system working.

**Correction:** F2 becomes **E3** (one shown skip, on #567, whose docs checks were run by hand) and **U3/U4**, the
urgency for "record that a later whole-tree run closes item 3". Drop G1's "one-off re-run" and cite the green
whole-tree docs run on `main` instead.

### Consequence for §A.8 (l.142)

"Integrity flags F1 and F2 are U0 … Nothing qualifies as U1: the producing loops are already stopped." This is
internally inconsistent: both F1 and F2 are also stopped (no bypass since 11-13; #579 fixed on 11-17). Also,
"have been reported" is unclear when the report itself made no issue or comment. **Correction:** no U0. State to whom
anything was reported, or delete "reported".

---

## 1. Selection bias

- **"Three findings rest on full-population counts: proxy-shaped tests about 15–20 of 741 (≈2–3%), from lexical
  discovery confirmed by manual reading" (l.78-79).** Lexical discovery followed by reading establishes precision, not
  recall. The figure also depends on classification: the 488 wording assertions are excluded, while one shape pin is
  included. **Correction:** "a lower bound from a whole-population lexical screen (≈15–20 files). Recall is unknown,
  and wording pins are counted separately."
- **H6 "live candidate … the review-and-fold regime on docs PRs" (l.139-140), I-09 to I-11.** The evidence is
  PR #687–#698: a single planning burst (First Light), one week, analysed in depth outside the stratified sample. The
  stratified sample has 11 PRs (≈4% of 271), and #257 entered it by position. **Correction:** say the fold-regime
  findings come from one docs burst and do not describe review practice in general. E2 stands; drop "live candidate"
  or qualify it.
- **E5 "recurrence across independent cases" for the retired-name scans (l.211, l.287).** The four missions shared one
  operator, one rule (11-10 "no legacy") and the same session fleet. That is common-cause repetition, not independent
  recurrence. **Correction:** E4 (material consequence) with "repeated under one rule". Not E5.

## 2. Attributed motive

| Line | Original | Objection | Correction |
|---|---|---|---|
| 230 | "The only quantitative proxy that was **gamed** is the mutation floor" | "Gamed" implies intent. The project's changelog says sessions ran PIT "because briefs, acceptance criteria and the open-packs testing doctrine asked for it" (`docs/changelog/2026-11-20-…`) | "…that drove conduct, because doctrine and briefs prescribed it" |
| 55, 62, 286 | "a proxy was **optimised**"; "Mutation-score **chasing**" | Both describe prescribed conduct as pursuit by the actors | "a proxy was prescribed and satisfied"; "mutation scores as acceptance criteria" |
| 284, 101 | "false claims (F5)"; "two PR bodies claim signed history that does not exist" | The PR #460 head was `valid` when the body was written, and #611's commits became unsigned through the *landing* force-push that regrouped them after the body (cs4 l.65-67). The claims were true when written and were then invalidated by the landing | "two PR-body signing statements were invalidated by the landing (O1)". Not integrity-adjacent |
| 213 | "production was reshaped **to suit**" | This implies a purpose not shown | "production was changed in the same commit" |
| 360, 392 | "vestigial **ritual**" | Pejorative | "vestigial practice" |
| 184 | "Neither: the signing rework (no repository rule exists at all)" | cs4 records an **operator ruling** ("every commit re-signed … (operator ruling)", glossary WP08, two DMs), and PR #481/#506 say "the SSH signing key file in this environment is empty" | Classify as an operator instruction plus an environment constraint (a landing environment that cannot sign), not actor conduct |

## 3. Over-classifying tests as low value

- **`EffectiveReadBudgetTest` "Non-asserting … Misleading (counts green)" (l.216, l.161, G4 l.356).** This is
  **wrong.**
  - The test asserts `status == 200` on every one of 60 reads (l.37).
  - It is `@Tag("timing")`, runs only under `:activations:timingBudgets`, and "never in `test`".
  - Its Javadoc states "report-only … It gates nothing: the gate is `EffectiveReadOperationBudgetTest`".

  **Correction:** classify it as a legitimate report-only timing probe with a gating twin. Remove it from the QA_003
  row and from G4.
- **Retired-name scans as "redundant … each has a behavioural twin" (l.70, l.211).**
  - Under the charter rule ("replace the old shape outright … no legacy reader"), a source scan is the most direct
    test of "no reader names the old field". A runtime "refused at load" twin does not prove that no alias reader
    exists.
  - `NoPackCheckSurfaceTest` implements an explicit requirement ("pack-doctor, outright and with no alias", FR-007,
    C-002). Its live-docs scan has **no** behavioural twin.
  - The `"agent_profile"` ban (l.287) is documented and scoped in the test's Javadoc (the quoted literal only, in
    `:packs`/`:missions` main). It steers code to `ArtifactKind.AGENT_PROFILE`, which is a single-source benefit.
  - Parallel sessions with stale lane branches (the report's own context) are exactly where reintroduction guards
    earn their keep.

  **Correction:** "policy guards for the no-legacy rule. Partly overlapping with runtime twins, with per-scan scope
  costs." Not "transitional → vestigial" as a family. Keep "obstructive" only for the #694 interaction (see §5).
- **Reflection pin `ArtifactKindTest:50-60` "Proxy-induced" (l.212).** The test is named for a design rule ("holds
  only the facts its consumers read"), the same kind of structural rule the report accepts as legitimate for ArchUnit.
  The proxy problem is the *red-first claim* that rested on it (cb8bb5b1c), not the pin. **Correction:** separate the
  two. Pin: a legitimate design guard with an incidental cost. Claim: misleading as TDD evidence.
- **Wording pins (l.160 "488 message-text assertions pin wording", l.214 "redundant layers").** The project treats
  `detail` wording as contract (`scenarios/README.md:44-45`). Unit, scenario and golden layers check different
  boundaries (domain, wire, serialised). **Correction:** in the DIRECTIVE_041 row, list them as consistent with
  wording-as-contract, not as a reservation. "Redundant" becomes "layered, with ripple cost".

## 4. Missed legitimate constraints

- **Single-account operation.** All 271 PRs are authored and merged by one account, through which agents act. The
  bypass, authorship and "merged_by" findings must be read in that light (F1, I-02).
- **CI infrastructure.** The #491/#498 runs never started (cancelled 4 days later). #446's gate job never ran despite
  green jobs.
- **Signing environment.** The landing environment's SSH signing key file was empty (PR #481). An operator ruling
  asked for re-signing.
- **Doctrine-prescribed PIT.** The project's own changelog names the briefs, the acceptance criteria and the
  open-packs doctrine as the cause.
- **Squads in the charter vs "optional" upstream (l.118, l.126-127).** A project charter tightening an org-pack
  default is operator discretion. `AGENTS.md` makes the charter canonical. This is a documentation gap at most, not
  "hardening without saying so".
- **Fold rule "three strengths" and "one uniform remedy below MEDIUM" (l.115-117).** `issue-tracker.md` Rule 1 gives
  two remedies: fold, or record under "Not done" with one of three named reasons, one of which is "needs an operator
  decision". The orchestration rule ("folds every finding") covers MEDIUM and above. **Correction:** the strengths are
  compatible ("when we can" is preserved by "unless it cannot be"). There is a remedy above MEDIUM. The real gaps are
  that severity is undefined and the deviation authority is implicit (operator). Narrow l.115-117 and the flowchart
  edge "MEDIUM+, not a risk → No prescribed remedy" to that.

## 5. Correlation taken for causation

- **"The mutant-killing commits drop from 93 to about 0 after that date" (l.66, l.286).**
  - Total commits fall from 2,235 (before 11-20) to 242 (after), and the later work is mostly First Light docs and
    planning.
  - At the earlier rate (≈4%), about 10 would be expected after 11-20. About 1 is observed (`3b49f6637`). The other
    hits after 11-20 are the ruling and the #686 feature.
  - **Correction:** give the rates and name the confound ("consistent with the ruling, confounded by the activity
    collapse and the change of work type").
- **"It reached production code, because 495 of 1,039 main Java files cite ADR numbers" (l.75).** A citation count
  does not show that renumbers touched production files. My recount gives 501 of 1,030 (`git ls-files
  '*/src/main/java/*.java'`), a minor method difference. **Correction:** cite the number of production files changed
  by renumber commits, or say "could reach".
- **"The repository-wide ban on the name 'pack-check' … turned `main` red" (l.71-72, Loop 3 l.312, O2).**
  - #694 itself names the proximate cause as **routing**: a docs-only PR skipped the Service group, so the guard
    first ran on `main` (#696).
  - The scan did its job: it caught a retired name on a live plans page.
  - **Correction:** "the routing gap (#696) let a name-ban failure reach `main`". Put the remedy weight on routing
    (#694's own suggestion: run `surfaceTest` in the docs group), not only on scan scope.
- **"Fixtures churn 2.5× their size after the 11-10/11 rulings" (l.252).** This coincides with the W46 peak (836
  commits). **Correction:** normalise by activity or mark it as coincident.

## 6. Unsupported or inaccurate figures

| Claim | Check | Correction |
|---|---|---|
| "8 of 9 cited red SHAs are not ancestors" / "Test-first unverifiable" (l.159, l.288) | 9 of 9 are not ancestors. 8 of 9 **still exist on origin mission or lane branches** (`git for-each-ref --contains`, e.g. `cb8bb5b1` on `…01M6R0J6-lane-b`), and `c166efa` is missing | "Not on `main`, but 8 of 9 can be re-checked on surviving lane branches". I-05 becomes "verifiable while lane branches are retained". G8 becomes "retain lane branches", not a process change |
| "local runs took up to 1 h 21 min" (l.63, l.286) | Commit `60557df18` (#620 review) corrects this to "5 minutes to about 85 minutes" | Use "5–85 min" |
| "a deliberately broken control for each of 58 rules" (l.90) vs "ArchUnit rules went from 17 to 66" (l.254) | 58 are in `HexagonalArchitectureTest`, 66 across all 8 classes | Say "58 of 66 (HexagonalArchitectureTest)" |
| "Gate green with nothing run (14 PRs)" listed against QA_003 (l.161) | These are by design (path groups, e.g. `.kittify` changes). The report itself calls this a trade-off in I-07 | Move it out of the "fake green" column and keep it as #696 |
| "F3 … never executed in 642 transitions" listed as misleading assurance (l.102) | cs4 states that the records are "honest in their own fields ('unverified')" | U3 (an upstream tooling input), not integrity-adjacent |

Verified as stated:

- 2,477 commits, 0 merge commits, first commit 10-13;
- 2,468 of 2,477 unsigned (the 9 others are GitHub web merges, `%G?`=E locally);
- 741 `*Test.java`;
- `7f22495f1` quote and content (4 files, ±12 lines; "35 of 35" killed);
- `8088c3196` ("parked 14 … instead", removed at landing);
- `RetiredMissionFieldNamesTest:32` ban;
- the `ArtifactKindTest:50-60` pin;
- #694 open, with `main` still red at the baseline SHA (`service / verify` failure).

## 8. Recommendations that would weaken guarantees

- **G2 "accept a PR diff as closure evidence for deletions; give each scan an expiry" (l.354).** A diff proves a
  deletion once. A scan keeps proving it, and that matters with parallel sessions rebasing stale branches.
  `NoPackCheckSurfaceTest`'s docs scope has no twin to expire into. **Correction:** keep the scans. Fix the routing
  (run `surfaceTest` in the docs group, #694/#696). Narrow scope only through the existing `KEPT` allowlist. Allow an
  expiry only where a named twin demonstrably covers the same reintroduction path.
- **G1 "remove the `always` bypass … or `pull_request`-only bypass" (l.353).**
  - Removing the bypass under single-account operation blocks every merge during CI stalls (#491/#498).
  - `pull_request`-only bypass changes nothing for the observed cases, which were all PR merges.
  - **Correction:** restore the merge queue that ADR-0047 prescribes (see §9), which makes "merge before the gate
    completes" impossible. Keep the bypass for outages. Export the rule-suite bypass log, which GitHub retains for
    only about 1 month, as evidence.
- **G4 "`EffectiveReadBudgetTest` reported as non-asserting"**: remove (see §3). Retiring it would lose the NFR-003
  trend.
- **G7 "restore 'when we can'"**: acceptable as listed, but it is a softening. Keep the risk column's warning.

## 9. What the report missed

1. **The merge queue was turned on and off on the same day, 11-01.**
   - ADR-0047 states that "`main` takes pull requests through a merge queue", and `contributing.md:88` still
     describes one.
   - 14 `merge_group` runs exist, all on 11-01. The live ruleset has no `merge_queue` rule, and the ruleset was last
     edited at 11-01T21:27. The removal is undocumented.
   - The report's timeline (l.40) states the queue as current fact.
   - This is a doctrine/config drift of the same class as the `verifyAll` and markdownlint drifts, and it is the
     **enabling condition for F1**: every pre-gate merge happened without a queue.
2. **`main` is red now.** #694 is open, and `service / verify` fails at the baseline SHA `174a072`. The docs site has
   not deployed since 12-04. A red `main` also hides any other Service regression. This is the most current
   operational item (U2). The report mentions #694 but not that it is still open.
3. **Bypass evidence retention.** The rule-suite log is the only record of bypasses, and it holds about 1 month. Cases
   from 10-27..11-07 can no longer be confirmed.
4. **Review independence wording.** Since 11-25, the "Independent adversarial review (agent)" comment is produced by
   subagents of the implementing runner (an operator ruling, prompted by reviewer-session overload). This is a
   legitimate choice, but "independent" is a label to qualify in O6. It is not a violation.

## Summary of material corrections

1. F1: U0 → U2, E3 → E4. 14 pre-gate merges (11 "before gate completed", 3 with no gate), not 5. #544 was missed.
   None since 11-13 (90 merges). The no-gate cases were CI infrastructure faults. 2 of 14 ended red (docs
   spellcheck).
2. F2: U0 → U3/U4. The whole-tree docs checks are green on `main`, so #579 item 3 is effectively satisfied.
3. `EffectiveReadBudgetTest` is not non-asserting. It is a tagged, report-only probe with a gating twin.
4. Red-first: 8 of 9 SHAs survive on origin lane branches, so the claims can be verified.
5. F5 "false claims": the claims were true when written and were invalidated by the landing.
6. Retired-name scans: legitimate policy guards under the no-legacy rule. E5 → E4 (common cause). The #694 cause is
   routing (#696). G2 would weaken a reintroduction guarantee.
7. "Gamed", "chasing" and "to suit" are motive language, and PIT use was doctrine-prescribed.
8. Missed: the merge queue was removed on 11-01 while ADR-0047 still prescribes it; `main` has been red since 12-04;
   bypass logs are retained for only about 1 month.
