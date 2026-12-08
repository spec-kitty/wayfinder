---
title: "Operation Crime Scene: corrections register"
description: Where a reviewer changed a finding in Operation Crime Scene - in each research stream, in the participant's analysis and in the synthesis - with originals beside corrections.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence, review]
sidebar:
  order: 11
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The record of what
> was corrected after each independent review. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

# Operation Crime Scene: corrections register

## Method

- **The research files are kept as written.** The rule for research is that a finished record is not revised ([research index](../README.md)). Each stream's report already holds its reviewer's corrections in its own review section, and the charter researcher also applied them in the body. Nothing was changed in those files here, except the three marked name replacements listed on the [hub](./README.md#public-suitability).
- **The synthesis was revised in place.** It was a draft when reviewed. Section 3 below lists what changed.
- **Originals and corrections are both kept.** Each row gives the original claim, the correction, and where to read both.
- **Nothing was re-checked in core or charter for this register.** The corrections in sections 1 and 2 are the stream reviewers', as recorded in the files. The aggregation checked the synthesis against the files only.

## 1. Core stream

Round 1: [core report](./core-report.md), section 11. The body above that section is the draft as reviewed; section 11 takes precedence.

| # | Original claim | Correction | Effect |
|---|---|---|---|
| R1 | Private-name shares of 35% (consolidation), 39% (next), 40% (coordination), 35% (runtime); 8.1% "private access" as a lower bound | Those shares are the union of two categories. Imports alone: consolidation 13.8%, next 30.3%, coordination 21.2%, runtime 12.3%, kernel 1.4%, ci 0.1%. "Private access" also matches test-local helpers, so it is an upper bound | Lower exposure figures by subsystem; the 10.8% overall figure stands |
| R2 | "Margin of 3 after #8024" | PR #8024 is open and unmerged at head. Head is red on the ceiling test (834 against 500; #8003 open). The margin is a forecast | The ceiling item is urgent because head is red, not because of a thin margin |
| R3 | The ceiling is "hugged" and measured "on the wrong platform"; an option to re-anchor on wall-clock time | The process count is a deliberate, deterministic early warning. The ceiling was never raised; each breach met real optimisation. The wall-clock option is withdrawn | H2 reclassified from proxy gaming to compensatory pressure on a deliberate proxy |
| R4 | #8000, #8002 and #8004 red only "because of global subprocess doubles" | True for #8000 and #8002. #8004 partly caught a real product defect | E-4 is split; half of #8004 is a counterexample |
| R5 | Pinning inventory: "52 re-derivations", vestigial | 52 counts every commit. About 7 are pure refreshes. "Vestigial" needs a row-by-row disposition first | Classification softened to transitional, possibly vestigial |
| R6 | 65 gate deletions in August; the fall in additions follows the October amendment | 81 by another counting method. The fall is in November and coincides with the release-candidate freeze | The causal reading is withdrawn; correlation only |
| R7 | Commitlint not relevant | Confirmed, and a minor instance added: tests keep template subjects compliant with a config that no workflow runs | A small H1/H4 instance |
| R8 | "Getter-like" tests at 5.4% | Low precision; not for prevalence use | Figure not used |
| R9 | E-5 titled as "evasion" | "A documented false-positive workaround". Both commits disclose themselves | Motive wording removed |
| R10 | Probe P3 as H1 evidence | A single case from the rare set. Illustrative only | Weight reduced |
| Headline | H6 for consolidation at E5; a U0-watch item | **E3/E4. No U0.** Ceiling at U1 for a different reason | — |

Round 2: [core addendum](./core-addendum.md), section 6.

| # | Original claim | Correction | Effect |
|---|---|---|---|
| R2-1 | Three per-incident exceptions plus one deferral in the removal path; compensatory accumulation raised to E4 | One exception was counted twice and one came with the original design. Two per-incident exceptions | Stays **E3 (n = 2)** |
| R2-2 | Three complete loops in consolidation; H6 raised to E5 | One loop holds cleanly. One is multi-cause. One started outside consolidation, and its issues were mostly misaligned test doubles | **H6 back to E4.** "This favours" the reading that fix work exposes old gaps |
| R2-3 | Nightly reds are closed "without naming a cause"; 141 | Causes are often recorded in manual comments, inconsistently (3 of 10). 141 counts per-suite issues, not red nights | N2 stands as "optional and inconsistent" |
| R2-4 | The user guide contradicts the documented residual | Confirmed, with the mechanism tightened: the residual also affects automatic rollbacks; the message in the earlier write-up does not fit this path without a second, kept branch; the commit most likely survives in the reflog | E-13 stays U1, "at its high edge" |

## 2. Charter stream

Round 1: [charter report](./charter-report.md), section 10, from the [round-1 review](./charter-review-round-1.md). The [incident working file](./charter-cs4-incidents.md) was written before this review and still shows the original flags.

| # | Original claim | Correction | Effect |
|---|---|---|---|
| R1 | Gate bypass F1: U0, E3; five cases | 14 of about 243 merges since 22 October: 11 before any green gate, 3 with no gate run because CI never started. Only 2 ended red, both on spellcheck. None since 13 November (90 merges). No document claims every merge passed the gate | **E4, U2** |
| R2 | Gate fail-open F2 (#579): U0; the retroactive re-check never evidenced | Found by the project, fixed in two days with a test that failed on the old code. The docs checks run over the whole tree and are green on `main` | **U3/U4** |
| R3 | A timing test "asserts nothing" and misleads | It asserts status 200, is tagged as a timing test and is documented as report-only | Withdrawn |
| R4 | 8 of 9 red-first commits not on `main`, so test-first is unverifiable | 8 still exist on mission branches; one is gone | Reworded: checkable off `main` while branches are retained |
| R5 | "False" signing claims; signing had no rule at all | The statements were true when written; the landing voided them. Signing followed a recorded ruling in mission decision records and an environment whose key file was empty | Reworded; not integrity-adjacent |
| R6 | Retired-name scans redundant, E5; accept a pull-request diff as closure evidence | Legitimate guards under the no-legacy rule; one has no twin. Common cause, so **E4**. The red `main` was caused by routing. The diff proposal would weaken the guard | Reclassified; the proposal withdrawn |
| R7 | "Gamed", "chasing", "optimised", "reshaped to suit", "ritual" | Removed or neutralised | Motive wording removed |
| R8 | Mutant commits 93 to about 0 shows the ban worked; renumbers reached production code | Total commits fell from 2,235 to 242, so about 10 would be expected. Citation counts show exposure, not impact | Qualified |
| R9 | "Up to 1h21m"; 58 against 66 rules; "one remedy below MEDIUM" | 5 to 85 minutes. 58 rules in one class, 66 in all. Rule 1 also allows "Not done" with a reason | Corrected |
| R10 | (missed) | The merge queue a decision record prescribes is not in the ruleset. `main` has been red since 4 December. The bypass log is kept about a month. Reviews called independent are run by subagents of the working session | Added |

Round 2: [charter addendum](./charter-addendum.md), section 5, from the [round-2 review](./charter-review-round-2.md).

| # | Original claim | Correction | Effect |
|---|---|---|---|
| R2-1 | A `required` directive reached missions through eight contracts; the signing rework "ran against" it; the incident reclassified as a governance conflict | 15 of 18 contracts name it, as scaffolding never edited. No evidence sessions saw its text. Its scope is contested. The real link is the CLI's unsigned commits colliding with session signing | **E1** for "ran against"; classification unchanged; a contributing cause only |
| R2-2 | A step title is an added cause of the trailer flips | A possible source only, E1 | Weight reduced |
| R2-3 | N-2 at E2; the decision required rewording a schema text | It required a citation in two schema files and a rewording of one journey. Neither was done, and the landing did not record it | **E3**, U2 stands |
| R2-4 | 16 restating tactics, one per selected directive | 12 apply selected shared directives, 4 apply the project's own | Corrected |
| R2-5 | The fold rule's three strengths are copies that drifted | Two rulings three days apart, each written to all its copies in one commit. The genuine copy-drift case is a stale "dropped" disposition | Mechanism corrected |
| R2-6 | #579 "broke" a stated mitigation; filed 14 November | The defect was in the gate's first commit, so the mitigation never covered it. Filed 15 November | Reworded |
| R2-7 | "Validation criteria such as"; "a concrete case with real cost"; H5 at E3/E4 | One directive, prevalence unmeasured; "a possible case"; **H5 at E3** | Weight reduced |
| R2-8 | (missed) | The CLI's unsigned automation relies on the directive. Narrow it, do not drop it | Caution added |

## 2a. The participant's analysis

The [participant analysis](./participant-analysis.md) carries its own list, "Corrections since writing". The research changed four of its points:

| Participant's claim | What the research found | Source |
|---|---|---|
| Signing is the strongest rework case, in core | In charter, the landing rebase voids the signatures the rework produced. In core's repository, signing rework is not corroborated: no signing gate exists | Charter I-01; core E-12 |
| Commit-message rework | No workflow runs the commit-message linter in core | Core report R7 |
| Thresholds attract work that stops just below the line | The ceiling was never raised and each breach met real optimisation | Core report R3 |
| The lexical gates and private-name coupling, mentioned lightly | Weighted more heavily by the core research | Core report E-5, E-7 |

A fifth point applies to the participant's own runners: reviews called independent are run by subagents of the working session (charter report R10).

## 3. The synthesis

The [independent adversarial review](./adversarial-review.md) checked the first draft of the [synthesis](./00-synthesis.md) against the files above. The table lists each material finding and what was done. Line and section references in the review are to the first draft.

The review made 41 numbered findings. All were acted on. None was rejected; four were adopted in a different form from the one proposed, and the table says which.

| Review finding | First draft | Now | Done |
|---|---|---|---|
| 1. An unsourced claim | The most urgent core item "has since been ruled on under core #8028"; "Already ruled" | The issue number and "already ruled" come from the dispatch brief for the page, not from any research file. The page now says so, says it saw neither the issue nor the ruling, and gives the review's own finding that no open issue tracked the matter at the baseline | Adopted in another form: kept, with its source named |
| 2. A forecast shown as a later state | "A later state is reported: 497 spawns" | 497 is what the open pull request would produce; head is red at 834 | Adopted |
| 3. A word attributed to the wrong author | The participant said thresholds were "hugged" | "Hugged" was the core draft's word. The participant's figures match the report's; its reading is not supported by core review R3 | Adopted |
| 4, 5, 6, 7. Small unsupported statements | A quotation used against its meaning; "two cases" of re-signing in core; "mutation runs continued"; "same model family" as if sourced | Quotation corrected; one case in core and one in a third repository; the one sourced exception run cited; the model statement labelled as the aggregating session's own knowledge | Adopted |
| 8. Framing of the U0 withdrawal | "Each stream first raised items at the most urgent level and withdrew them" | Charter raised two and withdrew them. Core raised none; it had one "U0-watch" item at U1 | Adopted |
| 9. Open data-loss residuals left out | Core E-9 at "U3 design" only | Two open residuals, the "may add git reads" warning and "U1 to stop the ceiling loop" added; two open issues added to section 9 | Adopted |
| 10. The scope and timing of the rollback finding | "An abort" | Also automatic rollbacks after a gate failure or refusal; two months old; "before 4.0.0"; "The release decision belongs to the operator." Moved to the first row | Adopted |
| 11. A second open nightly red in the raw data | Not mentioned | Core #8027 named as open and unexamined, in sections 1 and 14 | Adopted |
| 12. "No intervention", core half | The ceiling episode "can recur"; gate growth "already falling" | Head is red now and the release waits on it; the guide sentence and the residuals stay; the fall coincides with the release freeze | Adopted |
| 13, 14, 15, 16. Pre-review readings that survived | Core "stopped or slowed" a loop; chains "cannot be counted"; H6 at E3/E4; compaction as established | An effect of the amendment is not shown; attribution is "optional and inconsistent"; H6 at E4 after round 2; the compaction reading moved to the hypotheses | Adopted |
| 17. A reviewer's objection that the charter report had not applied | Upstream guidance "written down as obligation", as an observation | Both readings kept: the report's, and its reviewer's ("operator discretion", "a documentation gap at most", authority "implicit (operator)"). O4 reworded to what is observed | Adopted |
| 18, 19. Rows and a reviewer's horizon left out | I-08 at U2, U3; I-10 and I-11 absent | The reviewer's U3 shown beside the report's; I-10 and I-11 added, with the note that the fold findings come from one burst; the name-scan loop named as live in option 0 | Adopted |
| 20. Classifications softened without a source | "Misleading assurance" dropped from I-09 and N-2; E-1 as a trade-off | Restored as the sources have them | Adopted |
| 21. E5 dropped from three charter items | E4; E3 | E4 and E5; E3/E5, as the sources have them. The common-cause argument is not extended beyond where the reviewer applied it | Adopted |
| 22. What ended the renumbering | "Ended by generating the indexes" | Generation ended the index edits; a numbering rule answered the renumbers | Adopted |
| 23, 24, 25. The signing reconciliation | An interpretation: the readings "look at different layers"; "in both repositories the pressure comes from outside" | Relabelled a hypothesis. The core half of the "outside pressure" claim is marked as the participant's. The statement about the core method is limited to what the report records. An unresolved point inside the charter stream is added: operator ruling, or runner decision | Adopted |
| 26, 27, 28, 29. "Where the two streams agree" | Six agreements | Five, each saying which stream shows what. The point about reviewer independence is moved out: it is a charter finding and a fact about this operation, not an agreement | Adopted |
| 30. A favourable claim about conduct | "Both researchers record conduct as open and honestly disclosed" | Neither report attributes the difference to care; both record disclosed conduct, and charter also records undisclosed cases | Adopted |
| 31, 32, 33, 34. Details in sections 3 and 7 | Several | Inline suppressions added beside the empty register; the contract-entry claim replaced by the counts; "not stated" for discretion; "at landing"; Hy1 quoted; counter-cases to "reviews lower severity" added | Adopted |
| 35. The merge queue | "Reconcile the merge queue text with the ruleset" | Both directions listed, including restoring the queue, which strengthens the guarantee | Adopted |
| 36, 37. Counts and wording in section 7.7 | Three withdrawn proposals; "instead of narrowing the scan"; a core "researchers' own list" | Four; narrowing only through the existing allowlist; the ceiling option carries its risk; the core list labelled as this page's reading; "Do not delete wording pins wholesale" added | Adopted |
| 38. Omitted options and facts | — | The class-size signal added as an option; core E-8 added; the repair of E-4 noted as merged on 8 December; the silently dead report-only checks added to section 7.5; the dead-gate instance (R7) added to H1 | Adopted |
| 39. The participant section | "Two points have no counterpart"; three rows too generous | Most items have no counterpart, with examples; three rows corrected; "a few cases at E4" added to the note | Adopted |
| 40. The decisions section | "Decisions already known to the operator"; two rows carrying a preference | "Decisions named in the dispatch brief for this page"; the preferences replaced by pointers to the option rows, where the risks are | Adopted |
| 41. Small fidelity errors | An elided quotation; probe counts; "five fixes"; the First Light tally; the order of the urgent table | Corrected. The page now says that the order across the two repositories is its own | Adopted |

**What the review did not cover.** It read six files in full and the others by search. It did not review this register or the hub. It ran nothing. It shares a model, an environment and a coordinating session with the draft's author.

**What was not re-reviewed.** The synthesis as revised has not had a second review. The corrections above were applied by the aggregating session and checked by it against the research files.

## 4. After the Operation Legacy reports

The operator released seven reports of Operation Legacy on 8 December 2026, after the review above. They are earlier understanding at earlier commits and were not checked against core. The [Legacy pages](./legacy/README.md) hold the comparison. The research files are unchanged. These statements in the synthesis were changed:

| Statement before | With Legacy beside it | Kind of change |
|---|---|---|
| The Legacy reports "were not available to anyone in this operation" | Seven were read afterwards, at second hand. Excavation is still unavailable | Limit updated |
| The abort defect was "reproduced once, by Operation Independent Lives, in one fixture"; reflog survival "not shown" | Legacy observed it at three baselines through the real CLI and saw the commit only in the reflog; one lane and one work package each time | Evidence refined |
| The finding is U1 "at its high edge", to be settled "before 4.0.0" | Kept, with Legacy's rating beside it: a breach of a release gate and a blocker of the release candidate | Second rating added, not merged |
| The window is narrow | Kept, with Legacy's wider scenario beside it; unreconciled | Second mechanism added |
| The count of 28 "stays unverifiable" | Traceable to L2 line 102 and its table; it counts rows of four relation kinds over 15 fixes | Limit lifted; meaning narrowed |
| One clean fix-to-red-to-repair loop in consolidation | Kept, with Legacy's "4 of 4" beside it and its finding that the pattern holds for recovery, not for data loss | Refined |
| "The core stream found nothing about core's own reviews" | Legacy records no required approvals, no reviews on the pull requests it examined and one merge past a failing required check | Gap filled from Legacy, labelled as Legacy's |
| Ruling R4 described as the mechanism that blocks a release on a red nightly | R4 postdates every earlier candidate, each published with the check skipped | Qualified |
| Signing in core: three readings, rework unverified | Unchanged in standing. Legacy adds no rule, unsigned commits before and after landing, and CLI paths that disable signing | Evidence added |
| The architecture recovery assessment is "possibly" Legacy (core report section F) | They are separate; Legacy cites the assessment as prior evidence | Corrected in the synthesis; the core report is kept as written |
| Open decisions | Three decisions the Legacy plan already asks for are added; two rows gain Legacy's position | Added |
| Options | A subsection sets the core options beside the Legacy release plan | Added |

**Not changed by Legacy.** The hypothesis table for charter; every charter finding; the core findings on private-name coupling, gates, ledgers, lexical checks, red-first order and the agent file's size.

**Where Legacy and the core stream still differ**, both kept: whether one of three nightly-red issues partly found a real product defect (core review R4) or all three were test infrastructure (Legacy status); whether one cancelled-lane incident was fixed (core addendum) or partly resolved with a wrong printed remedy (Legacy, an hour earlier); the direction for the spawn ceiling.

**Checks made for this section.** 87 quotations from the Legacy reports were searched for in the files as received. All were found, one of them after its capitalisation was corrected on the page. The seven reports were not read end to end by the aggregating session, and this revision was not independently reviewed.
