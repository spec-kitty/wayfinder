---
title: "Operation Crime Scene: the Legacy release plan, read with the findings"
description: The documented plan for the core 4.0 release candidate and stable release - rulings, milestones, gates, batch and caveats - and what the Crime Scene findings change about them.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence, legacy]
sidebar:
  order: 2
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** This page reports a
> component's own release plan as its researcher documented it, and reads it
> beside the Crime Scene findings. It decides nothing, it is not a plan of
> Wayfinder's, and it authorises no work. The release decision belongs to the
> operator. Read the [limits](./README.md#limits-specific-to-these-pages) first.

# The Legacy release plan, read with the findings

**Labels.** [OBSERVATION] means "stated in the Legacy report cited".
[INTERPRETATION, this page] is a reading made here. Citations are to the
reports listed on the [hub](./README.md#the-seven-reports).

**Reading order of time.** The plan and the batch are dated 1 December at core
`538f41cf`. The status reconciliation and its addendum are dated 7 December.
The Crime Scene core stream read core about an hour after the addendum. So the
plan could not know of anything numbered 7989 and above, and the status
reports could not know of the two pull requests the Crime Scene stream saw
open or merging on 7 and 8 December.

## 1. The plan as documented

### Rulings

[OBSERVATION] Legacy reports five release rulings, recorded on 29 November. It
paraphrases them and marks them as relayed, not as the operator's own words
(PLAN line 452).

| Ruling | Text as Legacy gives it | Source |
|---|---|---|
| R1 | The release is the candidate rc9 and then 4.0.0, "in the present configuration with **no Charter or Events service integration**" | L0 line 35; PLAN line 459 |
| R2 | Before the stable release: fix the data-loss incident (core #7300) and the cross-Mission write (core #7887). "Fix both before stable"; "the candidate can be tagged first" | PLAN line 460 |
| R3 | Mark the research and documentation Mission types experimental | PLAN line 461 |
| R4 | Before the candidate is tagged: "Fix #7881, repair nightly"; "The nightly is repaired before the candidate is tagged; no waiver." | PLAN line 462 |
| R5 | The successor line is 5.0, "approved". No further text | PLAN line 463 |
| Not ruled | "Not ruled: who owns each fix, and dates." | PLAN line 464 |

Two cautions from Legacy itself. The scope "status files only" for the
cross-Mission guard "**is not an operator ruling**": it appears only in a pull
request body and a docstring (RC9 line 27). And the eight decisions the batch
asked for had "None explicitly ruled" by 7 December (STATUS line 129).

### Milestones, in the plan's order

[OBSERVATION] PLAN lines 210 to 222.

| Step | What | Done by |
|---|---|---|
| 1 | Confirm destination, merge authority and the supported envelope | Operator |
| 2 | Land the remediation batch, each item as a pull request | Operator merges |
| 3 | Assemble the release notes | — |
| 4 | "**Freeze `main`** at the batch head. That commit is the **rc9 SHA**" | Operator |
| 5 | Run the qualification on that exact commit | — |
| 6 | Tag the candidate; the companion package publishes before the CLI | Operator |
| 7 | Verify after publication on three operating systems | — |
| 8 | Candidate period: "Fix only stable-blocking items" | — |
| 9 | Stable batch, nightly on the stable commit, tag 4.0.0 | Operator |
| 10 | Closure and handover | — |

No date is given for either tag. The candidate period is proposed as "Minimum
5–7 days since rc9 publication, **or** at least N early-adopter upgrade
reports. The operator sets N." (PLAN line 258).

### What gates the release

[OBSERVATION]

| Gate | Requirement | Source |
|---|---|---|
| Nightly | A nightly run that succeeded on exactly the commit being released | L1 line 562 |
| Performance | A green performance job within 7 days, on that commit or an ancestor | RC9 line 105 |
| Re-run rule | "Any fix merged after `538f41cf` requires a new green nightly on the new SHA" | PLAN line 31 |
| Immutability | "Once tagged it is immutable. No re-tag; any later fix goes into a later candidate or stable" | RC9 line 100 |
| Issue closure | "Issues are closed only with this run's links" | RC9 line 116 |
| Not gated | The Windows job is not checked by the gate; no lane runs the serial timing tests | L1 lines 145, 148 |

### The remediation batch

[OBSERVATION] Twelve items, B1 to B12 (RC9 lines 51 to 64). "Every item except
B5/OD-2 and B11 is size S" (RC9 line 75). The four that matter for the Crime
Scene findings:

| Item | What | State at 17:40 UTC on 7 December |
|---|---|---|
| B1 | Keep the commit that a rollback displaces under a named reference, so an abort cannot strand it | "Not landed" (ADD line 151). The prototype also left references for the run's own commits that "have no deleter" |
| B2 | Correct the printed recovery for the refusal that its named remedies do not clear | "Not landed" (ADD line 152) |
| B4 | The fix for the cancelled-lane incident, with its remedy text | Partly landed; the printed remedy "still fails" (STATUS line 119) |
| B9 | Release process: restore the nightly gate on a tag push; a recovery runbook | Not landed (STATUS line 64) |

Summary on 7 December: "1 landed (B5); 1 partial (B4)…; 1 overtaken and
re-posed (B6 → F-1); 9 not landed" (ADD lines 165 to 168).

### State on 7 December

[OBSERVATION]

- The candidate is "**not cut and not qualifiable today**" (STATUS line 32).
  "No candidate commit is frozen" (STATUS line 36).
- The last green nightly was on 1 December, on `538f41cf`, by manual dispatch.
  The six after it were red, four of them on that same commit (STATUS lines
  877 to 883). "No nightly has run since" (ADD line 21).
- "The remediation stream is **converging**: the fixes are targeted, red-first
  proven and upstream-respecting." "The **overall release is not converging**,
  because merges outside the approved remediation keep adding scope and
  regressions, and no candidate is frozen." (STATUS lines 376 to 377.)
- "No previously closed failure class recurred" since 1 December (STATUS line
  372).
- A proposed landing queue ends in a freeze, with publication "outside this
  queue's authority" (ADD lines 252 to 266).

### Caveats the plan states about itself

[OBSERVATION]

- "How often D1 and D2 occur in practice (a concurrent coordination writer) is
  not established" (PLAN line 295).
- "One lane and one WP for D1 and D2 … Multi-lane behaviour is untested" (RC9
  line 338).
- Not exercised: Windows and macOS, one Python version, fourteen agent
  harnesses (PLAN lines 940 to 950).
- "Nothing in CI or release qualification exercises" the events library
  version that a fresh install resolves (PLAN line 32).
- Four merges were made after a statement that it did "not authorise
  additional merges"; "No ratification was found" (PLAN lines 47, 353).
- "**The tag-push nightly gate has never passed for any 4.0 rc**" (RC9 line
  31).
- "A failing reproduction test is not containment" (RC9 line 28).
- Residuals awaiting acceptance by the operator are listed, with two open
  data-loss residuals among them (L2 line 193).

## 2. Where the plan's own checklist rests on a proxy

[INTERPRETATION, this page] The commission's question can be put to the plan's
qualification checklist (RC9 lines 100 to 125). The sorting is this page's.
Legacy sorted some of these itself, and its evidence standard already excludes
"an issue closure, a mocked test… or a green PR check" as sufficient on its
own (L1 line 14).

| Checklist item | Kind | Note |
|---|---|---|
| Nightly "75/75 green" on the exact commit | A count and a green check | Legacy records issues closed "on green shards inside red run #117", and one suite that "selected 0 tests… so its green carries no information" |
| Performance green "on that SHA or an ancestor" | A green check on a stand-in commit | An ancestor's run stands in for the released commit |
| Timing pass "recorded" | A record exists | The item says recorded, not passed |
| Release notes "state" three things | A section is present | — |
| Maintainer "confirms" publishing credentials | An attestation | Not visible to a read-only researcher |
| "Catfooding log opened" | An artefact exists | — |
| Executed-recovery tests: the "commit reachable from a named ref; output names it; printed recovery lands it" | **A verified state** | "They are part of the qualification set, not mocks" |
| "Build twice: wheel, sdist and companion hashes are identical"; published hashes equal the built ones | **A verified state** | — |
| Upgrade: "Mission data byte-identical; second upgrade a no-op" | **A verified state** | — |

[OBSERVATION] Legacy names several proxies in the existing release process on
its own account: an installability check that "proves only that the package
*resolves*, not that it has the right *content*"; an upload option that
"checks by **filename only**"; an install check that "runs only `spec-kitty
--version`" (RC9 line 723; PLAN line 937).

[INTERPRETATION, this page] The plan is the strongest counterexample in this
dossier to a blanket reading of the hypothesis. Its closing evidence for the
integrity items is a state observed through the real CLI, and it distrusts a
green check by rule. The items that remain proxies are the ones where the
state is expensive to observe (a full nightly) or not observable by the
researcher (credentials).

## 3. What the findings change about the plan

[INTERPRETATION, this page] Each row reads a plan item beside a Crime Scene
finding. "More serious" and "less serious" are readings, not rulings.

| Plan item or caveat | Finding beside it | Reading |
|---|---|---|
| "The remaining work is small and well-bounded" (PLAN line 27, 1 December) | Head red on the spawn ceiling on 7 December; three more nightly-red issues from one merge; a further one, core #8027, open on 8 December and unexamined | **More serious.** The sentence predates those reds. Legacy's own status of 7 December already says the release is not converging |
| Any fix after the baseline needs a new green nightly on its commit | The plan's two pending data-loss fixes add git reads; B1's prototype adds one per restore (RC9 lines 219 to 221). The spawn ceiling test runs in the nightly (participant's analysis; not stated in Legacy) | **Coupled.** The fixes the plan needs most can breach the ceiling that the nightly enforces. The plan does not check them against it |
| Keep the ceiling at 500 (STATUS line 325; ADD line 213, proposed) | Synthesis option 1: documented headroom by an owner's ruling | **Two directions, both on the table.** Legacy's reason is policy: "budget regressions are fixed, not waived". The core researcher's is that guards should not pay a proxy cost inside data-loss paths. Neither has measured what headroom the two pending fixes need |
| B1 closes the abort window in code | Core E-13: the user guide still says an abort "never overwrites a commit that someone else added" | **The plan is silent on the sentence.** Closing the window would make the sentence true; until B1 lands, the guide overstates. Legacy's "before rc9" is earlier than the core addendum's "before 4.0.0" |
| B1's prototype leaves references with "no deleter", and a text pin removed the hint that would tell an operator how to remove them (RC9 lines 245 to 253) | Core E-5 (a text check shaping correct output); compensatory accumulation | **More serious.** The fix for one liability is recorded creating another, through a mechanism the core stream had found twice. Legacy already recommends an operator decision on it |
| R4, "no waiver" | Every earlier candidate went out with the nightly check skipped; the gate on a tag push has never passed | **Decision needed where the two meet.** Legacy's decision OD-3 asks for it. The Crime Scene matrix should not describe R4 as the practice so far |
| "Issues are closed only with this run's links" | Core option 8: record a cause when a nightly-red issue is closed | **Neighbouring, not the same.** A run link shows the fix was qualified. It does not record what caused the red |
| Closure of three incidents "rests on PR tests" | Core addendum N3: "'fix-test green' is not 'incident fixed'"; only one fix's tests were shown to discriminate | **More serious**, by the same reasoning on both sides |
| The cancelled-lane incident "still reproduces" (1 December) | Core addendum: fixed; fix tests green at head | **Less serious** for the destructive half. The printed remedy was still wrong at 17:40 UTC on 7 December |
| Fix tests for four incidents unqualified by a nightly | 115 of 115 pass at the Crime Scene head | **Less serious** for those tests at that head |
| Whether the stranded commit can be recovered | Core review: "most likely survives in the branch reflog until gc"; Legacy: observed in the reflog | **Slightly less serious.** No file shows a recovery from the reflog being carried out |
| Merge authority undecided; four merges not ratified; one merge past a failing required check | Synthesis: a vocabulary for deviation authority is missing in core as in charter | **Same gap, now with instances in core** |
| The plan's only governance-text change is an amendment to two release gates (B12) | Core options 3 to 7: test entry at the public boundary, red-first by state, lexical gates, ledgers, the agent file | **The plan gives none of them a milestone.** They are outside a release-qualification plan's scope; that is an observation, not a fault |
| R5, the successor line | Core option 9: avoid the destructive window by design | **Silent.** L2 offers a diagnosis that fits it: two recurring mechanisms "both follow from status and planning records being tracked files on code branches" (L2 line 771), "not as a design" |

## 4. Milestones, as a reader of the findings might order them

[INTERPRETATION, this page] This is a reading aid. It is not a plan, it sets
no dates and it changes no component's plan. It lists which Crime Scene items
fall before which of the plan's own milestones, by the plan's own rules.

| Before | Items the findings attach to it | Why there |
|---|---|---|
| The freeze | The spawn ceiling (core E-3): fix in product code, or headroom, or both. The decision on R4 against the waiver history. Merge authority | The plan needs a green nightly on the frozen commit, and the ceiling test is in the nightly |
| The candidate tag | The abort window (B1) and the first recovery defect (B2), by Legacy's own ruling of them as blockers. The user-guide sentence (core E-13), if B1 does not land first | Legacy: "D2 must be fixed before rc9". The core addendum would allow the guide correction instead of the fix |
| The stable tag | The two open data-loss residuals: acknowledged or fixed. The second-fixture check of the abort defect. A cause for each nightly red since the last green | R2 puts the data-loss fixes before stable. The addendum's two actions are "before 4.0.0" |
| No milestone in this plan | New tests at the public boundary; red-first by state; lexical gates; transitional ledgers; the agent file; the stock of private-name tests | Not release-qualification items. They are in the [synthesis](../00-synthesis.md#10-intervention-options), rows 3 to 7 and 21, for whoever owns them |
| The successor line | The design question of the destructive window | R5 names 5.0 and says no more |

## 5. Caveats this page adds to the dossier

- The synthesis took its picture of the release from the core stream alone.
  Legacy shows more blockers than that picture held on 7 December, and none
  of them is a Crime Scene finding: a locked dependency with advisories, an
  events-library drift, unassembled release notes, an undecided support
  boundary for the orchestrator interface, the release process itself.
- The plan and the findings were made at different commits a week apart. A
  row above that sets a 1 December plan item beside a 7 December finding
  compares across that week.
- Whether B1 or B2 landed between 17:40 UTC on 7 December and the Crime Scene
  head an hour later is in no file. The dispatch brief for this dossier names
  later pull requests for the rollback matter; no research file or Legacy
  report mentions them.
- That the spawn-ceiling test runs in the nightly comes from the participant's
  analysis. Legacy does not say where it runs.
