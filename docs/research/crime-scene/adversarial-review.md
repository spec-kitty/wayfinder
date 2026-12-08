---
title: "Operation Crime Scene: independent adversarial review of the synthesis"
description: The reviewer's report on the first draft of the Operation Crime Scene synthesis - fidelity to the research files, understatement, overstatement and the page's own readings.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence, review]
sidebar:
  order: 10
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The report of the
> reviewer who checked the first draft of the
> [synthesis](./00-synthesis.md) against the research files. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as the reviewer wrote it.** Section and wording references are to the
> first draft, not to the synthesis as it now stands. What was done about each
> finding is in the [corrections register](./corrections.md#3-the-synthesis).
> The reviewer was a subagent of the aggregating session, given a fresh brief
> and the files, and not the draft's reasoning. It ran nothing and read only
> this dossier. Its last section states its own limits. One local path was
> shortened to "this dossier folder".

# Operation Crime Scene: independent adversarial review of the synthesis

**The brief.** The reviewer was asked to check the draft against the research
files in both directions, overstatement and understatement: fidelity of at
least 40 specific claims; use of pre-review figures; selection bias; motive
attribution; over- and under-classification; unsupported prevalence;
causation; urgency; recommendations that would weaken a guarantee; the page's
own interpretations; the reconciliation of the signing findings; the
separation of the participant's view and of the operator's decisions;
internal consistency; and plain errors.

## Verdict

- The synthesis is mostly faithful on numbers. Of about 75 specific claims checked, about 55 match the sources, including nearly all counts, baselines and corrected evidence levels.
- It uses the corrected (post-review) findings for the big items: charter U0 flags, core E5, spawn ceiling, private-name shares, scans, signing claims.
- The weakest area is understatement on the core side. It leaves out open data-loss residuals, a second open nightly red in the raw data, the wider reach of the E-13 window, and the "before 4.0.0" timing. It also introduces an unsourced "already ruled under core #8028" and presents a forecast (497 spawns) as "a later state".
- The second weakest area is the synthesis's own generalisations. Several items in "where the two streams agree" and in 7.1, 7.3 and 7.7 rest on one stream or on the participant only.
- Two stale causal or pre-review readings survive: core "slowed" its gate growth (R6 withdrew that reading), and "cannot be counted from core's records" (R2-3 corrected it).
- Several charter reviewer objections that the charter report never applied are dropped silently, and they all cut in the favourable direction.
- Some classifications are softened without a source: "misleading assurance" is dropped from I-09 and N-2, "proxy-induced" from E-1, and E5 from three charter items.
- Section 10 omits the charter reviewer's one guarantee-strengthening option (restore the merge queue) and under-states the risks of "no intervention" for core.
- Motive language is largely clean. The one problem is a favourable character claim ("open and honestly disclosed") applied to both streams.

## Material findings

Files are in this dossier folder.

### Unsourced or misrepresented facts

1. **material — §1 urgent table row 2, and §14 row "Core #8028".**
 - Synthesis: "The operator has since ruled on this matter under core #8028; the ruling was not among this page's inputs" and "Already ruled".
 - Source: "#8028" appears in no research file or data file. `core-addendum.md` §6 R2-5 says "No open issue tracks D2: **Confirmed**."
 - Why it matters: it contradicts §13 ("This page checked each statement against the research files and nothing else"). It also makes the highest-edge U1 item read as handled, when nothing in the sources says what was ruled.
 - Correction: remove it, or move it to a clearly labelled out-of-dossier note with a citation. Do not use "Already ruled" as the research's contribution. State R2-5.

2. **material — §1 urgent table row 1.**
 - Synthesis: "[PARTICIPANT] A later state is reported: 497 spawns against the ceiling of 500."
 - Source: `participant-analysis.md` §1.4 says "#8024 brings consolidate to 497 … The ceiling was restored". `core-report.md` §11 R2 says "PR #8024 is open and unmerged at head… The margin of 3 is a forecast from a proposed change."
 - Why it matters: nothing dates the participant's text after the baseline. The synthesis presents the forecast that R2 corrected as a later state, and its own §12 calls the margin "a forecast".
 - Correction: "The participant reports the figure the open PR #8024 would produce (497). The research found this to be a forecast; head is red."

3. **material — §12 last row, and §8 row "Thresholds…".**
 - Synthesis: 'Participant | … thresholds "hugged"' and standing "Corrected".
 - Source: "hugged" is the core researcher's word (`core-report.md` E-3 "Spawn ceiling hugged"). It does not appear in `participant-analysis.md`.
 - R3 corrected the core draft. The participant's factual statement (work ended at 497, 3 of headroom) matches the report's own 498 and 497 figures. The participant's "Corrections since writing" list does not include it.
 - Correction: attribute "hugged" to the core draft. For the participant row, say "interpretation not supported by R3; the figures stand as a forecast".

4. **minor — §7.3 History row.**
 - Synthesis: "Charter's own comparators with a churn ratio near 1.0 are explained 'from their age'."
 - Source: `charter-cs3-churn.md` l.570-571: "(Modules created after 11-13 … also show about 1.0, but that comes from their age, so they are not used as comparators.)" The actual comparators (`check_docs.py` 1.10, `service/profiles` 1.06) are explained by property-style checks and a settled shape.
 - The quote is used against its meaning. Correct or delete it.

5. **minor — §7.1 "What stays open".**
 - Synthesis: "whether the rework happened in core… The participant names two cases."
 - Source: participant A1 names "#8020 baec9451; open-packs #364 28fc7f1". One of the two is in open-packs, not core. It also names unsigned merges #8008 and #8017, and a trailer rewrite on #8021.
 - Correction: "one re-sign case in core, one in open-packs".

6. **minor — §7.4.** "Mutation runs also continued under the named exceptions" has no support in any file. The sources say only that the one post-ban mutant commit "comes from the weekly report" (`charter-cs2-tests.md` l.162) and that exceptions exist. Delete it or source it.

7. **minor — §7.6 table.** "Same model family throughout" is stated in no research file. Label it as the aggregator's own knowledge, or remove it.

### Understatement on the core side

8. **material — §1 "No U0 finding stands".**
 - Synthesis: "Each stream first raised items at the most urgent level and withdrew them after its own independent review."
 - Source: true for charter (F1, F2). False for core: `core-report.md` §A says "**No U0 finding established.** One U0-watch item… Recommendation: U1".
 - "No U0 finding stands" is itself faithful. The framing is not, and it supports the §7.6 line that reviews mostly lower severity.
 - Correction: "Charter raised two U0 flags and withdrew them. Core raised none; it had one 'U0-watch' item at U1."

9. **material — §§1, 6, 9, 10: open data-loss residuals omitted.**
 - Source: `core-addendum.md` (b) says "the residuals #7935 and #7944 are still open". `core-report.md` §A says "The two remaining R2 data-loss fixes may add git reads". E-9 carries "U3 (design), U1 (stop the ceiling loop)", marked "unchanged" in the addendum.
 - Synthesis: E-9 row shows only "U3 design". #7935 and #7944 appear nowhere.
 - Also omitted from §9: #7791 (open: `accept` offers a waiver it cannot apply) and #4937 (open: refusals exit 0), which the addendum (row 4) uses to corroborate the "refusal whose repairs do not clear it" class.
 - Correction: add these to the E-9 row and to §9.

10. **material — E-13 scope and timing (§1 table, §6, option 2).**
  - Synthesis describes the case as "an abort".
  - Source: `core-addendum.md` R2-4 says "the residual also affects automatic gate FAIL/REFUSE rollbacks, not only `--abort`"; "the drift is two months old"; (b) says "either fix it or correct the guide before 4.0.0" and "**The release decision belongs to the operator.**"
  - The mitigating facts are kept (narrow window, reflog). The widening facts and the release timing are not.
  - Correction: add all three.

11. **material — raw data: a second open nightly red.**
  - `data/core/nightly_red.tsv` row 1: `8027 2026-12-08 open Nightly suite red: acceptance-bdd`.
  - The synthesis (and the addendum prose) treat the spawn ceiling (#8003) as the one open red. Under R4 any nightly red blocks the release.
  - Correction: state that the raw data lists #8027 as open and unexamined.

12. **material — option 0 (no intervention), core half.**
  - Synthesis risk: "the ceiling episode can recur before the release; ledger and coupling costs keep charging."
  - Source (§11): "head is red now… the release (R4) waits on it."
  - It is not a possible recurrence; it is a present state. The risks also omit E-13 (the misleading guarantee stays in the user guide) and the open residuals.
  - The benefit "gate growth is already falling" is given without R6's caveat that the fall coincides with the release-candidate freeze.
  - Correction: restate the risks and add the caveat.

### Stale or pre-review readings

13. **material — §1 agree-list item 5.**
  - Synthesis: "Each project noticed at least one proxy loop itself and stopped or slowed it."
  - Source: for core this is the body's "Governance noticed and partly corrected the rate at which gates were added". R6 corrected it: "Attributing it to the amendment is correlation only" (marked material for the causal reading).
  - §5 and §7.5 of the synthesis are careful on this; §1 and option 0 are not.
  - Correction: "Core amended its gate rule; an effect is not shown."

14. **minor — §5 core, last bullet.**
  - Synthesis: "Fix-then-defect chains cannot be counted from core's records."
  - Source: `core-addendum.md` R2-3: N2 stands as "cause attribution is optional and inconsistent", not "cannot be settled from core".
  - Also omitted: "141 is per-suite issues, not distinct red nights".

15. **minor — H6 core level.** §1, §8 and §12 row 8 say "E3/E4". The addendum's final headline, which takes precedence, is "**H6 stays at E4.** One clean consolidation loop; recurrence is partial." Use E4, and note that round 1 said E3/E4.

16. **minor — "Established insights" (§11) and §3 "Core: order is rebuilt at compaction".**
  - Source: R10 says '"Fits compaction" is an inference' and P3 is "Illustrative only". Method limits: "Author dates … can be reset… indicative, not conclusive".
  - "Commit order… is mostly a product of the landing or compaction policy" is listed as established for both repositories. For core it is an inference from 65 of 122 pairs within two minutes.
  - Correction: move the core half to hypothesis, or qualify it.

### Reviewer objections dropped (charter)

17. **material — "graded upstream guidance written down as obligation".**
  - Where: §1 H5 cell; §3 squads row; §9; O4 (listed as an Observation).
  - Source: `charter-review-round-1.md` §4: "A project charter tightening an org-pack default is operator discretion. `AGENTS.md` makes the charter canonical. This is a documentation gap at most, not 'hardening without saying so'."
  - The charter report did not apply this, and the synthesis repeats the unreviewed reading with no counter-reading.
  - Same review, on the fold rule: "the strengths are compatible… There is a remedy above MEDIUM… the deviation authority is implicit (operator)". The synthesis says "nobody is named to accept a deviation".
  - The addendum later says "two unreconciled rulings", so two readings exist. Keep both. O4 should be an interpretation, not an observation.

18. **minor — I-08 horizon.** Review round 1 §6: "U3 (an upstream tooling input), not integrity-adjacent". The synthesis keeps "U2, U3" and option 16 "U2/U3". Note the reviewer's reading.

19. **minor — H6 charter "live candidate", I-10 and I-11 absent from §6.**
  - The report keeps I-10 (claims ahead of evidence; "Caught every time"; "Legitimate assurance working") and I-11 (fold regime on docs PRs, E2).
  - The reviewer said the fold findings come from one docs burst.
  - The synthesis drops both rows without saying so. I-10 is counter-evidence; I-11 is the only loop the report calls live. The name-scan loop is also "live, bounded" in the report's diagram; the synthesis never says so.

### Classification changes without a source

20. **material — softened.**
  - I-09: source "Ordinary defect amplified by orchestration; **misleading assurance**", consequence "a false claim kept in the record". Synthesis drops both.
  - N-2: source "Living-documentation miss in a contract artefact; **misleading assurance; touches PROJECT_002 (2)**"; review round 2 calls the omission "**undisclosed**". Synthesis: "Living-documentation miss".
  - E-1: source "proxy-induced (ritual), legitimate assurance (purpose)". Synthesis: "Trade-off; ritual rebuilt, purpose met", and §3 adds '"retro-manufactured" is insufficient evidence', which the core source never says (H1 is "Weak to moderate", E3).

21. **minor — E5 dropped.**
  - Hotspot C: source "E4 and E5" (`charter-cs3-churn.md` l.515), synthesis "E4".
  - Hotspot B and I-14: source "E3/E5", synthesis "E3".
  - No review section made these changes; the review's common-cause argument was applied only to the scans. If it is being extended, say so and label it as this page's reading. It would then apply equally to I-01 and I-03, which keep E5.

22. **minor — §5 charter hotspot C.** "128 index edits and 8 renumbers… ended by generating the indexes." Generation ended the index edits. Renumbers ran to 11-06 and were answered by a numbering rule and a merge queue (`cs3` l.546-547). That queue ran on one day only (review round 1 §9).

### Section 7.1 (signing reconciliation)

23. **material — item 1.**
  - Synthesis: "The method did not search pull-request bodies for re-signing, so it does not show the rework absent."
  - This is an inference about the core method. The report says only "lead only", "none found in workflows", "the lead may concern another repo or a pre-fork period".
  - Item 2 implies only charter checked signature status. Core did too: "10,695 N, 227 E since 2026-09".
  - Correction: reword as "the report records no search of PR bodies", labelled as inference.

24. **material — item 3.**
  - Synthesis: "In both repositories the pressure to sign comes from outside the repository."
  - For core this rests only on the participant. No core research finding supports it, and the sentence does not say so.
  - It also omits a contradiction inside the charter stream. The report and review round 1 say a "recorded operator ruling" asked for re-signing. The addendum says those decision records were made by `claude-runner`: "those are not operator rulings". It also omits "the landing environment's key file was empty".
  - Correction: mark the core half [PARTICIPANT], and list the operator-ruling versus runner-decision point as unresolved.

25. **minor — item 4.** "One point where the participant's view and a research finding agree." N-1's collision is E3 in charter's records. The agreement is between a charter finding and a participant claim about core. Independence of the two is not shown; N-1 was itself prompted by a supplied earlier write-up.

Both readings are otherwise kept fairly. The "different layers" explanation is plausible but should carry [HYPOTHESIS], not [INTERPRETATION].

### "Where the two streams agree" and other own interpretations

26. **material — item 1 and the brief answer.**
  - Synthesis: "Both found that most assurance is real… Both name the guarantees that must not be weakened."
  - Charter says so explicitly. Core does not: it says "Do not read these numbers as low-value prevalence" and that samples "were mostly behavioural", and it has no must-not-weaken list.
  - §7.7's core list "by the researchers' own lists" is assembled by the synthesis from risk cells.
  - Correction: label the core half as this page's reading.

27. **material — item 6.** Reviews "run by subagents of the session whose work is reviewed" is a charter finding (R10, by the reviewer, who adds "a legitimate choice… It is not a violation") plus a fact about this operation. The core stream found nothing about core's own reviews. It is not an agreement between streams. In §7.6 the finding is attributed to "the charter researcher"; it was the reviewer's.

28. **minor — item 3 and O8.**
  - Synthesis: "prose that was not wrong" / "reword correct prose, in both repositories".
  - For charter, review round 1 §5 says: "The scan did its job: it caught a retired name on a live plans page." The report says "dated prose".
  - "Correct prose" is contested for charter. O8 should not be an Observation for both.

29. **minor — item 2.** For core, only order is shown lost. Signatures and authorship are charter-only.

30. **material — §7.3 "What does not explain it".**
  - Synthesis: "Both researchers record conduct as open and honestly disclosed."
  - Core says this. Charter is mixed: "Misinterpretation by actors" (inline suppressions, stale README, model-named trailers); I-09 "a false claim kept in the record"; metadata rewrites "disclosed only in PR text"; merge-queue removal "undocumented"; the N-2 omission "undisclosed".
  - A favourable character claim is still an inference about conduct, and here it is selective.
  - Correction: "Neither report attributes the difference to care; both record disclosed and undisclosed cases."

31. **minor — §7.3 and §3 details.**
  - "suppression register at 0" omits "while 6 inline suppressions exist" (charter report A.4).
  - "Charter's tests mostly enter at the contract" is unsupported: 7,202 unit methods against about 1,040 scenarios.
  - §3 cell "Charter: none needed so far" (discretion) has no source.
  - 'removed at review' should be "removed at landing" or "reverted".
  - §14 "attended cloud sessions": the source says only "these cloud sessions".

32. **minor — §7.5.** The sorting is labelled as this page's, which is correct. The Hy1 paraphrase ("cost more over time") is stronger than the source ("cheaper to remove by generation than to keep guarded"). No other fault found.

33. **minor — §7.6.** The line "Almost every correction… lowered a severity" is roughly true. Counter-cases exist: the bypass count went from 5 to 14 and E3 to E4; N-2 went E2 to E3; core R2 found head is red; core R7 added an instance. The I-09 row mixes charter's own project review with this operation's reviews.

34. **minor — §7.4.** The reasoning is sound and properly hedged, apart from finding 6.

### Recommendations (§10 and §7.7)

35. **material — option 11 and the merge queue.**
  - Synthesis: "reconcile the merge queue text with the ruleset".
  - Source: review round 1 §8: "restore the merge queue that ADR-0047 prescribes… which makes 'merge before the gate completes' impossible", and it is "the **enabling condition for F1**".
  - Together with option 14 (G4 retires "ADR-0047's merge-queue text"), the only route offered is to align the text downward.
  - Correction: list both directions.

36. **minor — withdrawn count.** §7.7 says "The reviews caught three". §10 lists four (adds "retiring the timing probe"). The review also flags G7 "restore 'when we can'" as "a softening". Make the counts agree and mention the softening against option 17.

37. **minor — §7.7 bullets.**
  - "instead of narrowing the scan": the sources allow narrowing ("Narrow scope only through the existing `KEPT` allowlist"; G2 "Scope… away from dated plans").
  - Spawn-ceiling headroom is listed under routes that "keep the guarantee"; the source names the risk "a looser ceiling hides real regressions". Say so there.
  - The must-not-weaken list omits "Do not delete wording pins wholesale".

38. **minor — omitted options and facts.**
  - G10 (class-size signal, report-only, U3/U4) is neither offered nor listed as withdrawn.
  - Core E-8 is absent from §6.
  - E-4 omits that #8021 merged on 8 December (repaired).
  - Charter's report-only checks "silently dead or red for days" (Sonar, CPU budgets; `cs5` l.540) are absent.
  - Core R7 ("a proxy kept for a dead gate") is absent from H1 and from the §8 commit-message row.

No option in §10 reintroduces a withdrawn proposal. Options 1, 5, 6, 7, 12, 17 and 20 carry their named risks.

### Section 8 (participant) and section 14 (decisions)

39. **minor — §8.**
  - It is clearly separated and labelled.
  - "Two of the participant's points have no counterpart" understates: L1-L3, L6, L8, L9, L12, A3, A5, A8 and A10 were not examined either.
  - "The consolidation axes… Partly corroborated, at a lower level": the research did not examine the reconciliation axes, and the participant claimed no level ("candidate").
  - "Checks placed only in the nightly… Corroborated in both": charter's case is a path-routing gap, not a nightly-only check.
  - The note omits the participant's own "A few cases reach E4".

40. **minor — §14.**
  - The heading "Decisions already known to the operator" is unsupported for ADR-0085, DIRECTIVE_029 and the vocabulary rows. Nothing in the files says the operator knows of them.
  - Two rows carry recommendations: "The researcher prefers documented headroom…" and "narrow it, do not drop it". Both are attributed, but they sit under "This page recommends none of them".
  - "The proximate cause is routing, not the scan" is more absolute than the review ("not only on scan scope").
  - The signing-policy bullet "(both; …)": core research raised no signing decision.

### Small fidelity errors

41. **minor.**
  - Quote "is folded before it merges": the source text is "**is folded** into the pull request **before it merges**" (`cs5` l.365). It is elided without a mark.
  - §2: "three probes on 5 test files" — P3 ran on 2 files at historical commits.
  - §9: "five named fixes" — the body lists six, including #8009.
  - §9 First Light: "checked five… Three…/One…/One" counts L5, which is not one of the five, and leaves out L6. "Pin not honoured" is also a "stated promise the code does not keep", not only a decision with unstated consequences.
  - Urgent table order: U-levels come from two researchers with no shared definition (§2 says so), so the cross-stream ranking is the page's own. E-13 at "high edge" should probably be first.

Internal consistency of §§1, 6, 10 and 12: levels and horizons agree, except for the H6 E3/E4 versus E4 point, the E5 drops, the three-versus-four withdrawn count, and "forecast" (§12) versus "later state" (§1).

## Claims checked and found correct

| Claim | Source |
|---|---|
| Baselines `f8affddd…` (7 Dec) and `174a0729…` (8 Dec) | core-report header; charter-report §0 |
| 21,970 commits; 2,477 commits, 13 Oct to 8 Dec | same |
| 4,417 files; 52,100 functions; 1.39 M vs 0.53 M lines | core-report C.1 |
| 5,633 = 10.8% private imports | C.2 |
| Subsystem shares 30.3 / 21.2 / 13.8 / 12.3 / 1.4% | §11 R1 |
| P1 59 of 215; P2 5; "not a suite-wide rate" | C.3 |
| 2 of 122; 65 within two minutes | §A H1 |
| Gates 13 to 311; 109 of 310; E3 | §A H4 |
| Additions 13, 25, 35, 69, 82, 101, 62, 22 | §B |
| "correlation only"; 65 or 81 deletions | R6 |
| Churn ratio about 1 to 2.3-3.9; "an association only" | D.1 |
| 31 KB to 136 KB; 23.7 to 38.6 k; 49.8 to 83.7 k | §B, D.2 |
| Ceiling 500, breach 834, #8003 and #8024 open, E4, U1 | E-3, R2, R3 |
| "a deliberate proxy whose margin is being eroded by genuine new guard reads" | §11 headline |
| #8004 partly a real defect | R4 |
| Pinning 52 commits, about 7 refreshes; "needs a row-by-row disposition first" | R5 |
| E-5 "documented false-positive workaround"; #5708 | R9 |
| E-7 E4, U1 new, U3 stock | E-7 |
| E-13 E2/E3, U1 "at its high edge"; guide quote; "most likely survives in the branch reflog" | core-addendum (b), §6 |
| #8009 reachable, 2 of 2, "the documented default" | addendum row 2 |
| 115 passed; 14 strict messages; 3 of 10 | addendum |
| Two exceptions (E3); one clean loop; "favours" | R2-1, R2-2 |
| "complementary, not competing" | addendum (d) 4 |
| "I corroborate it rather than claim discovery"; "a separate, earlier source" | core-report §F, §0 |
| Core signing quote (7.1); E0 | §A H1, E-12 |
| "very large; high risk of losing guarantees" | §G |
| 14 of about 243; 2 red on spellcheck; none since 13 Nov (90); E4, U2 | charter-report R1 |
| `main` red since 4 Dec; #694 open; docs not deploying | R10; review §9 |
| 2,468 of 2,477 unsigned; about 10 PRs; E4/E5; stopped about 21 Nov | I-01 |
| 9 signed, early web merges | cs4 l.92 |
| 741 files; 7,202 methods; 94 features; about 1,040 scenarios; 197 controls | charter-report §C |
| 58 of 66 rules with controls | R9 |
| 4 of 5 mutants; survivor inferred | §C |
| 488 / 78 / 4 golden; 52 files | §C |
| 23.5% / 2.7% / 81%; "ordinary pre-merge review polish" | §D; cs3 l.46 |
| Median 2 test files, 0 docs; about 1 changelog and 2 ADRs | cs3 l.293 |
| 60 commits, 12 amendments, 15 days | §D |
| 128 index edits (65 + 63), 0 after 11-01; 18 days | cs3 l.517-527 |
| 93 before, about 1 after, 2,235 to 242, about 10 expected | R8; review §5 |
| 8 of 9 red SHAs survive on branches | R4 |
| I-07 E3, U3/U4 | review §7 |
| I-08 642 transitions; "unverified" | I-08; review §6 |
| 271 merged PRs recomputed; #544 missed | review §7 |
| N-1 15 of 18; E1 / E3; U3 | charter-addendum (c) |
| N-2 E3, U2, PR #697 | addendum (c), R2-3 |
| N-4 E3, U3 | addendum (c) |
| "sign them if signing works"; "a values question for the Architect…" | addendum (b), (d) 3 |
| 16 restating tactics; `overrides` contradicted | addendum (a) |
| "not a consumer"; 159-line charter; "no exception" | cs5 l.279; cs3 l.205; cs5 l.324 |
| #293 guard reads contract; expected-red list | cs3 l.223, l.339-342 |
| ADR-0030, 0031, 0084, 0085 decline representation | cs5 l.501 |
| Three withdrawn proposals and reasons | charter R6; core R3; review §8 |
| Participant's five claims; "weighted the lexical gates…" quote | participant-analysis §1, corrections |

## What the review could not check

- I read only the files in this directory. `core-report.md`, `core-addendum.md`, `charter-report.md`, `charter-addendum.md`, `charter-review-round-1.md` and `participant-analysis.md` were read in full.
- The four charter working files, `charter-review-round-2.md` and `charter-r2-first-light-verification.md` were checked by targeted search and partial reading, not end to end. Omissions from those files may be under-reported.
- Of `data/core`, only the nightly-red and PR lists were inspected.
- `corrections.md`, `adversarial-review.md` and `README.md` were not reviewed, apart from a search of `corrections.md`. Claims the synthesis makes about them (hash checks, public suitability, the commission's wording and scales) are unverified.
- I ran nothing and did not open core, charter, GitHub or the Independent Lives dossier. Every "correct" above means "matches the research file", not "true of the repository".
- Whether #8028 exists, whether #8024 has merged, and the current state of any issue are unknown to me.
- I share a model, an environment and a coordinating session with the author. I was briefed by that session, so my blind spots likely overlap with the synthesis's. This review is not independent in principal, model or data.
