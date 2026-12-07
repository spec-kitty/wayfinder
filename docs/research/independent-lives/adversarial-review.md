---
title: "Operation Independent Lives: independent adversarial review"
description: The independent review of the draft synthesis and its reports, with twenty claims checked against Core and the contradictions between reports settled or left open.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence, review]
sidebar:
  order: 10
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The report of the
> independent adversarial reviewer the commission requires, on the draft
> synthesis as committed at `fa21e0e`. Kept as the reviewer wrote it, with
> local scratch paths shortened. Line numbers refer to the files at that
> commit. What was done about each finding is in
> [corrections](./corrections.md). Read the
> [evidence limitations](./README.md#evidence-limitations) first.

# Operation Independent Lives: independent adversarial review

Read-only; nothing edited. Core checked at `831a3271`. "Synthesis" is
`00-synthesis.md`; reports are in the same folder.

**Overall:** the synthesis is careful about most labels and limits, but its
headline answer leans on the narrower "nobody asks about need" account and
states it more universally than Core supports. Three statements it relies on
are wrong or unconfirmed at the baseline (M1, M3, M4).

## MAJOR

**M1. "Only one check asks about need" is wrong at baseline, yet labelled established.**

- Where: synthesis:34 ("[OBSERVATION] Every check Core makes before removing a lane asks whether content is safe elsewhere. Only one asks whether something live still needs the thing"), :54 ("Established by observation at baseline"), :204.
- Its source labels this [INTERPRETATION] (wp1b:456-461); the synthesis upgrades it.
- Core has other need-type holds on lane removal:
  - Consolidate keeps every lane after a coordination teardown refusal: "left in place as evidence" (`consolidation/lane_cleanup.py:342-360`, `phase_teardown.py:1459-1463`). It is visible in the probe output (`out/s1.txt`: "Kept lane-a COORDINATION_TEARDOWN_REFUSED").
  - The prune keeps a Mission lane as `mission_owned` unless the Mission is released, and keeps it while a consolidation record is active (`workspace/landed_worktrees.py:451-452, 485-510`).
  - O2 "No live process" is a current-use check, not a content check (ADR 2026-11-06-1:58). WP6 5.2 itself says the obligations "concern loss of content, a live process, and races"; the synthesis drops that.
- What is true: no check asks about dependent lanes or pending operations, except the one predicate.

**M2. "Missing responsibilities: one" and "conflated at one seam" under-count the synthesis's own sources.**

- Where: synthesis:34-35. The five bold verdicts at :34-38 carry no label and no citation, and they are the actual answers to the commission.
- Other missing-responsibility candidates in the reports, absent from sections 1, 9 and 10:
  - A per-Mission ownership boundary on paths (#7887 family: relay section 6 "strongest counterexample"; WP3 20; Core `docs/changelog/unreleased/7887.fixed.md`, `7929.fixed.md`).
  - Who owns a file both branches author (wp1b 30).
  - "No step owns removal" (WP6 counterevidence).
- Conflations off the "one seam": the context record (WP6 4.4), the review lock in the worktree (WP6 4.6), the landed-coordination ref as evidence and retention (wp1b 31-32), the coordination branch (wp1b 29; relay section 6).

**M3. "Implementation defects … are the larger share of the cases" (synthesis:37) is unsupported.**

- Seven of sixteen rows is not a majority.
- "No to the lifetime hypothesis" is not the same as "implementation defect": the seven include #7887 (ownership boundary), #7941 (shared rule, unowned input) and #7940 (two implementations).
- The parenthesis lists "races between writers" and "a restore rule that does not check ancestry", but #7300 and "D2" are "partly" rows, not among the seven (wp3:296, 300).
- It contradicts synthesis:447 ("Counts are not rates").
- The 3/16 figure is an artefact of row-cutting: #7931 is split into two "yes" rows, while #7954/#7955 and #7887/#7929/#7930 are merged into single "no" rows. The synthesis's own table (:83-97) has 15 rows, not 16.

**M4. "Fails closed in every reported case except the original #7300 and D2" (synthesis:181; "loses nothing" :185) is wrong.**

- `7887.fixed.md`: "a squash that rewrote another Mission's `status.json` landed at exit 0".
- `7940-…fixed.md`: "deleted unjudged and the envelope reported success".
- wp1b:512-514 is worse: it says every case but "D2" was a refusal, although #7300 itself was a loss at exit 0.

**M5. The "missing recorded fact (how this Mission lands)" counter-reading was not checked against the code beside it.**

- Where: synthesis:38, :194, quoting wp1b 33, which rests on a summarised draft-PR page.
- `acceptance/__init__.py:2342-2365` (`_has_lanes_to_consolidate`: "the Mission still has lanes for `spec-kitty consolidate` to land") and `_lands_by_consolidation` (:2323-2339) are computed in `perform_acceptance` at :2411-2421. They feed the instructions only. The cleanup runs two lines later, unconditionally (:2425-2426).
- So Core holds a judgement on landing and uses it for wording. This fits "exposure deficiency" better than "missing fact". No report read these lines.

**M6. Section 10 builds on the hypothesis it says not to formalise.**

- synthesis:405 says not to formalise continuity of required availability ("It is a hypothesis").
- Yet :383 ranks the need-question first, "ordered by how much evidence supports" (:381, unlabelled and unsupported). Its "two incidents" include #8009, which was never run; running it is rec 12, ranked last.
- :400 proposes as first catalogue exchanges "does anything live still need this" as a query and response, "a request to retire or preserve", and "availability … against a continuing commitment".
- The first of these lifts a Core warning helper (`get_dependents`, WP6 5.1) into a domain interaction.
- The Git-specific caveat (WP3 5 and 29; the worktree-manager warning) appears at :207 but not in sections 9 or 10 (:318, :383, :399-400).

## MINOR

1. **Labels: interpretation as observation, "established" for reading only.**
   - synthesis:34 "[OBSERVATION] Two incidents passed through that gap" is causal.
   - :35, :58 "Core keeps six pairs of lifetimes apart — Established by observation" rests on WP6 [INTERPRETATION]s, read not run, and one ADR whose header is `status: Superseded` (2026-04-03-2). Not disclosed at :299, :317 or :361.
   - :204 "Two incidents followed" counts #8009, which was not run.
   - :259 L1 "Demonstrated" rests on #8009 "by a summarised page".
   - :288-289 label relay-only counts [OBSERVATION].
2. **"D2" as a violated stated guarantee (synthesis:86; WP3 33) is arguable.**
   - Guide :285 protects a commit added "since then", that is after the recorded tip. The probe's foreign commit sat beneath it.
   - Core documents a same-phase foreign-commit residual (`rollback.py:66-70`; Accepted ADR 2026-09-19-1:239-241). wp1b 18 calls it "neighbouring" without showing the difference. The synthesis omits it.
   - Likewise #7300 was a named open residual and #7881 was disclaimed by the guide. These are stated non-guarantees, not "implied" contracts (:36 "widest pattern" is the synthesis's own superlative; WP3 33 does not say it).
3. **"#8009 should be read as current" (synthesis:99).** Reachability needs the pushed PR head to carry the approved lanes' tips. WP6 7.3 raised this and nobody verified it. The label [OBSERVATION] "open" (:34) is an inference from two code sites plus a summarised page.
4. **#7881 cause is used both ways.** synthesis:75 says "Unresolved"; :205 counts "a branch that never existed" as observed support; wp3:303 states "was never created" flatly, against WP1a 8 ("likelier", "unresolved").
5. **#7887 is marked "Historical" (synthesis:96)**, although the fix's own fragment says "Another Mission's other planning files are not judged". That limit is current.
6. **Unreleased.** Every "historical" row is unreleased: all fragments are under `docs/changelog/unreleased/`, `pyproject.toml` reads 4.0.0rc9, and the clone has no tags. Synthesis:79 says so only "where a report checked"; :34 "closed" and section 2 do not say it.
7. **Leads not disclosed.** wp1b:207, 279 ("matches the lead given for D1/D2") and :345 show the coordinator supplied leads. Synthesis:446 presents "D1"/"D2" as "behaviour the researchers verified themselves". The individual assignments are not in the dossier.
8. **Section 9 "Lacks" lines** (synthesis:328, :346) read as proposed additions. :346 presumes recovery-statement ownership sits with operational awareness on WP3's own Signal/Signpost reading.
9. **Other repositories.** The planning, events and charter repositories named in the brief are not shown as read (only WP5 searched planning). Synthesis section 12 does not say so.
10. **Relay figure not reconciled.** The relayed "amendment headings 3 to 25" (synthesis:288) sits beside Core's own "five landing ADRs carry 41 amendment headings" (WP5 3).

## NIT

- wp1b:85 "merged as `44205daa`": that is a single-parent docs commit, not a merge.
- WP6 5.1 lists two `get_dependents` call sites; there is a third (`cli/commands/agent/tasks.py:1671`, `list-dependents`, informational).
- synthesis:327 attributes glossary text ("independent of the environment that produced it") to the collaborative execution page.
- synthesis:217 `"Is now part of"` is lower case in WP4.
- synthesis:386 "three refusal texts pointing at a source that may be gone": WP1b says gone or "does not work as described".
- Branch: the brief and WP2 name an earlier working branch; WP3 names the current one.

## Ground truth (20 checks)

| # | Claim | Result | Evidence |
|---|---|---|---|
| 1 | ADR 2026-11-06-1 Accepted; O1–O8 hold no dependant or pending-operation condition | CONFIRMED, qualified | `docs/adr/4.x/2026-11-06-1-…md:4, 55-64`; O2 is a live-process check |
| 2 | One predicate for "live lane needs cancelled lane", and where it is called | CONFIRMED | `reconciliation_kernel.py:212-227`; call sites only `acceptance/__init__.py:2297` and `reconciliation_canceled.py:748` |
| 3 | The cancelled-dependency hold is "the only need check" | WRONG | See M1 |
| 4 | `pr_mode_lane_cleanup` removes approved lanes | CONFIRMED by reading | `acceptance/__init__.py:2296-2306`: only `held` is filtered; removal still needs the PR-head landing proof and retention. Not run |
| 5 | ADR statuses | CONFIRMED | Accepted: 2026-09-19-1, 2026-09-29-1, 2026-10-04-5, 2026-11-06-1, 2026-11-06-2, 2026-11-01-1, 2026-06-05-1. Superseded header with "remains in force" note: 2026-04-03-2. Proposed: 2026-11-06-4, and the 2026-11-06 amendment of 2026-04-03-1 (:219) |
| 6 | Reverse-dependency query feeds warnings only | CONFIRMED in substance | Three call sites, all warnings or listing |
| 7 | Rollback compares tip equality only | CONFIRMED | `rollback.py:13-19, 1049-1055`; `pre_landing_foreign_commits` occurs 0 times in the file |
| 8 | #7956 change deletes the landed-coordination ref on a containment refusal | CONFIRMED | `phase_teardown.py:1173-1184`; `git show 538f41cf` adds `_refuse_unlanded_pre_landing_commits_clearing_landed_ref` |
| 9 | Guide wording | CONFIRMED verbatim | `recover-from-interrupted-merge.md:237-242`, :285, :303 ("Kept the consolidation record so nothing is lost") |
| 10 | Fixes are on main | CONFIRMED | `4b203b0d`, `4fa8b433`, `705ae3c6`, `a1b7dd51`, `c788f45c`, `538f41cf`, `214e8116`, `803d0450`, `acf03045`, `a425eb0b`, `2236eb12` are all ancestors of HEAD; all unreleased |
| 11 | Prune rule (WP6 M19: "judged on landing proof, not on Mission status") | WRONG | `landed_worktrees.py:451, 485-489`: Mission status gates eligibility; the landing proof then applies |
| 12 | Who clears the lane-tip ref | See (c) below | `claim_base.py:132-180`; `lane_cleanup.py:558` |
| 13 | Claim refusal for a missing approved lane | CONFIRMED | `reconciliation_claim.py:466-471` |
| 14 | Default pr mode; "Run the mission consolidation when ready" | CONFIRMED | `acceptance/__init__.py:1749-1758, 2198` |
| 15 | ADR 2026-10-04-5 amendment premise | CONFIRMED verbatim | :238 |
| 16 | "Missing recorded fact" of how a Mission lands | NOT CONFIRMED | See M5 |
| 17 | "Fails closed except #7300 and D2" | WRONG | See M4 |
| 18 | Operator-ruling guarantee in the test header | CONFIRMED verbatim | `tests/integration/test_accept_consolidate_canceled_lane_7881.py:3-5, 17-19, 23` |
| 19 | #7300 guarantee and residual | CONFIRMED | `tests/terminus/test_7300_pre_landing_foreign_commit.py:132`; ADR 2026-09-19-1:59-60, :625 |
| 20 | WP5 counts | CONFIRMED | 400 commits, 89 `fix` subjects, 2026-11-20 to 2026-12-05 |

**Probes** (`probes/wp1b/`, read, not re-run):

- "D1": CONFIRMED. `s1` and `s2` resume exit 1 with a different refusal (late window); `s3` abort exit 1; `s5` byte-identical copy exits 0. Six first runs all refuse.
- "D2": CONFIRMED that no ref contains the commit. `s4`: target "NOT restored", coordination branch restored, exit 1, "nothing is lost", `refs containing injected: []`, object exists. `s6` (clear disabled): the landed-coordination ref still contains it.
- NOT CONFIRMED from the saved outputs: wp1b:231-234's `git fsck --unreachable --no-reflogs` and "the branch reflog still showed it". Neither script runs fsck or reflog, so "reachable only through the reflog" is unevidenced in the artefacts.

**Quotations:** more than 35 sampled across the synthesis, WP1a, WP1b, WP3, WP5 and WP6 against Core, the commission, the supporting notes and the candidate pages. All verbatim apart from the two nits above.

## The contradictions between reports

- **(a) "Independent" arrival.** Handled honestly at synthesis:40 and :443. But wp1b:461 and wp5:175-177 still say "independently", and :40 lists five sources before the caveat.
- **(b) #7300.** Handled honestly: "Partly, and disputed" (:83).
- **(c) Who cleared the lane-tip ref. WP1a 16, WP5 row 13 and the relay are right.** The terminal hook clears it once every work package of the lane is terminal (`claim_base.py:132-180`, called from `on_wp_terminal`). Accept's cleanup clears it only after a branch delete (`lane_cleanup.py:558`), as a residual path. Core's test header says "normally already cleared". The changelog wording that WP6 4.1 quotes as [OBSERVATION] (wp6:100) overstates accept's role. The synthesis adopts the hook reading silently (:92, :205) and does not flag the conflict.
- **(d) #7881 cause.** Marked unresolved at :75 and :427, but used as fact elsewhere (minor 4).
- **(e) Prune rule. WP1b is right; WP6 M19 and 5.5 are wrong or incomplete.** It is two-stage: pr-mode acceptance or `merged_at` releases the lane, then the landing proof against `<remote>/<primary>` applies. Synthesis:302 repeats WP6 5.5 without noting the conflict.
- **(f) The hold. WP3 24 and WP6 5.2 are right.** One removal caller (accept) plus one refusal (consolidate's claim); the predicate's docstring says so (`reconciliation_kernel.py:215-218`). wp1b:460-461 ("two of the five callers") and its table row at :447 are wrong. The synthesis takes the right reading (:200) but cites WP1b 35 in support (:34, :54) without flagging it.
- **(g) WP4 "one cleanup path, now changed" (wp4:86).** Not surfaced. The synthesis states the coupling is current (:194) yet cites WP4 scenario 2 in support of the Architect's expectation (:42).
- **(h) One regression versus 28 chains.** Handled honestly (:290), apart from the [OBSERVATION] label on relayed counts.

## Bias

- **Replacement:** not presumed.
- **The adviser's lifetime hypothesis:** not presumed. If anything it is under-weighted by "one seam" (M2).
- **Narrower hypothesis:** over-credited. It is the first bullet, the first row of section 2, recommendation 1 and the first catalogue candidate, on a universal claim that is false as worded (M1), with two incidents of which one was never run.
- **Counterevidence:** the ownership-boundary case and the writer races get table rows but nothing in sections 9 or 10.
- **The Architect's expectation:** "supported" (:42) rests on reading and on counted, not run, test files. That is stated.

## Historical versus current

Stated or implied current without a baseline run:

- #8009 (:34, :99, :204); WP5 L1 "demonstrated" (:259).
- #8010 and #8011 carry a bold "Open" at :92 and :95; this is softened at :99.

Implied fixed or closed where only unreleased or partial:

- All "historical" rows (minor 6).
- #7887 (minor 5).
- wp4:86 "now changed".
- "#7931 closed for one caller": unit tests only, and the nightly end-to-end test was not run (stated at :55).

Fairly stated: #7940, by commit presence only.

## Gaps against the commission

- **WP1.** No release-assurance records; relay only (stated). The reading of "subsequent operational qualification" as #7936 is WP1a's guess and is not listed in section 11. "Intended operational workflow" is thin for #7881. The synthesis table drops the local/interaction/systemic classification column.
- **WP2.** Commissioning: nothing. Refusal of assigned work: unsourced illustrations only, and nobody was tasked to look for a declining mechanism in Core. Recovery semantics are thin. No external source was consulted.
- **WP3.** Fulfilment: no evidence (stated).
- **WP4.** Nine of eleven scenarios are constructed; "the relevant Legacy workflow" is unidentified (stated).
- **WP6.** Nothing was run.
- **Deliverable 7.** The causal diagram is in WP5 only.

## Public suitability

- wp1b:148 and the common brief carry a local scratch path that includes a tool name and a session identifier. Redact both. The WP1b path is also stale: the probes now live under `probes/wp1b/`.
- The brief's local checkout paths are harmless but local.
- The probe outputs contain temporary-directory paths.
- No model names, credentials or personal data were found.
- Verbatim reuse of the unpublished reports cannot be checked.

## Verified and sound

- Section 12 limits and the convergence caveat.
- Handling of (b) and (h).
- The quotations.
- Accepted status of the three ADRs at synthesis:59.
- Fix ancestry.
- The "D1" probe result, and the "D2" no-ref result with its counterfactual.
- The rollback rule and the #7956 ref deletion.
- The single cancelled-dependency predicate and its two call sites.
- The Git-specific list (:236-249).
- "What should not be formalised yet", apart from the M6 tension.
- No design, entity, lifecycle state, migration or programme is proposed; the candidate pages are called candidates throughout.
