---
title: "Operation Crime Scene: a participant's view of guard friction"
description: The dispatching session's own analysis of operational friction from strict guard adherence - a participant's view, mostly E1 to E2, with no frequency data.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 40
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** **A participant's view, not a research finding.** The session that dispatched the work wrote it from what it saw. It is biased towards noticing cost, mostly E1 to E2, and has no frequency data. The research later corrected parts of it; its own "Corrections since writing" list says which. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `orchestrator-friction-analysis.md` (sha256 `bc202331f9f4` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.


# Operational friction from strict guard adherence: the orchestrator's view

**Author:** the dispatcher session. **Status:** the operator asked for my own analysis. It was not given to the Crime Scene researchers.
**Basis:** what I saw while dispatching core, events, charter and open-packs work over roughly three weeks.
**Evidence level:** mostly E1–E2, meaning artefacts I saw and purpose mismatches I inferred in context. A few cases reach E4, where rework or delay actually happened. I checked individual facts on GitHub when I reported them. I measured no frequencies, so this is not a prevalence claim.

**Corrections since writing:**
- The charter research showed that history rewriting at landing voids signatures; 2,468 of 2,477 commits on charter main are unsigned.
- The core research found commit-message and signing rework uncorroborated in core: no commitlint workflow runs and no signing gate exists. In core the signing friction lives in session rules, not in the repository.
- The core research weighted the lexical gates and private-name test coupling more heavily than I did.
- The charter research also flagged that "independent" reviews are subagents of the working session. That applies to runners I dispatched too.

## 1. Summary

1. Most friction comes from several guards defending the same guarantee at different layers, each failing closed on its own terms, rather than from any single guard. Signing is the clearest case: the CLI, the session permission classifier, the agent's git proxy and the merge rules each impose a separate requirement.
2. Guards are bound to SHAs, while authorisation is about content. Landing authorisation names a head SHA. Any guard-driven rewrite (re-sign, trailer scrub, rebase for freshness) changes the SHA and voids the authorisation, even when the content is identical. Guards thereby generate re-authorisation work.
3. Agents read "preferred" as "blocking". Runners stop progress on recommended practices: one adversarial review, red-first evidence, blast-radius test counts, a changelog fragment for trivial changes. They do not escalate whether the practice is proportionate here. The governance text rarely states severity or waiver authority.
4. Thresholds attract work that stops just below the line. #8024 brings consolidate to 497 git spawns against a 500 ceiling. The ceiling was restored, but it now has 3 processes of headroom and will not absorb the next small change.
5. The governance text is itself an enforcement cost. Core's CLAUDE.md/AGENTS.md is very large and narrates refusal codes, residuals and amendment history inline. Agents conclude that everything is a gate, which encourages over-compliance (H5) more than any single rule does.

## 2. Where lifecycle progression stalls

- **L1. Approval-stamp bound** (LANE_MOVED_AFTER_APPROVAL, APPROVAL_STAMP_MISSING). Any commit made after approval needs re-review, even a trivial fix or a reverted canceled-WP commit (#5720 ruling). It does close "unreviewed content lands". The severity is uniform whatever the diff. Assessment: legitimate assurance. U3: re-approval proportional to the diff.
- **L2. Origin-freshness gates** (ORIGIN_STATUS_STALE / ORIGIN_LANE_STALE / ORIGIN_REMOTE_AMBIGUOUS). In cloud sessions the remote is often legitimately ahead because runners work in parallel. The `warn` opt-out exists but is rarely used, because using it looks like weakening a gate. Assessment: discretion exists but is not exercised (H5). U1: state when `warn` is appropriate.
- **L3. Topology and write-checkout refusals** (WRITE_CHECKOUT_OCCUPIED / _DIRTY, TOPOLOGY_SETTLEMENT_REFUSED, LANES_PROTECTED_TARGET_REFUSED). Each is reasonable alone; together they make mission start-up a refusal maze. #5550 relaxed the cross-branch rule once already. Assessment: proliferation (H4). U3: check for overlap.
- **L4. Consolidation reconciliation axes.**
  - Each of six or more axes was added after an incident, and each came with strict-xfail residuals and an attestation escape hatch: blob attribution, approved-content presence, canceled content, closed world, approved bound, line attribution.
  - Assessment: the strongest H4/H6 candidate (incident → axis → residual → attestation flag → new incident class). U3: inventory each axis by the guarantee it protects.
- **L5. Acceptance preceding consolidation** (#8009). Fixed under option B without a consolidation redesign. Assessment: transitional complexity, correctly bounded by the operator.
- **L6. Discovery-interview refusal.** Runners answer the interviews ritually to get past the gate. Weak value for small, well-scoped work. Assessment: H1 candidate; transcripts would be needed to confirm.
- **L7. "ALWAYS run spec-kitty dispatch".**
  - The Op record is useful. The commit that closes the Op is made unsigned by the CLI, so it creates signing debt.
  - The Op's commit_link goes stale after a rebase (#8023).
  - Assessment: a ritual artefact with downstream cost (H1/H6). U1.
- **L8. Test-evidence sections in PRs.** Runners spend large effort on exhaustive counts (#8021: about 47k tests across shards) and on attributing reds that were already on main. The landing decision mostly relies on CI. Assessment: proxy evidence (H1/H2). U2: define a minimal evidence set.
- **L9. Exactly one adversarial review per PR.** Applied even to a 3-line lock bump (#8020). Low value for trivial diffs, high value for #8024-class changes. Assessment: disproportionate when uniform (H5). U1: scale review to risk.
- **L10. Red-first reproduction.** Valuable in #8021 (exactly the 7 nightly reds); ritual for dependency bumps. Where the red-first commit was reconstructed after the fix, it is H1. Core research: 2 of 122 pairs were retro-ordered, and 53% were authored within 2 minutes, which looks like compaction.
- **L11. Spawn ceiling 500.** The count regressed to 834 and was fixed to 497. The test runs only in nightly shard 4, so a PR cannot show it on its own head. The ceiling caught a real regression (a counterexample), but its placement delays the signal. Assessment: a narrow margin (H2); the proxy sits far from the change. U2.
- **L12. Nightly-only security scan.** 30 filelock advisories reached main (#7999). This is under-enforcement at the PR boundary; #8023 moved the check onto PRs.
- **L13. Landing queue rules.**
  - #8021's head moved after I reported it (064f7ec6 → d2920414), which voided the authorisation.
  - #8017 was merged by auto-merge; under the queue rules, an unqueued merge sends the queue back to the start.
  - Assessment: integrity yes, but each rewrite costs a full re-verify. This is where SHA binding and guard-driven rewrites interact badly.

## 3. Artefact checks

- **A1. Commit signing.**
  - The CLI makes Op-close commits unsigned.
  - The session classifier blocks force-push unless the operator approves in that same session; an approval relayed from elsewhere does not count.
  - Runners amend or re-sign as a result (#8020 baec9451; open-packs #364 28fc7f1).
  - Merges still landed unsigned commits: #8008 with 12 unverified commits, #8017 with 9.
  - Assessment: the strongest E4 case. The tool produces non-compliant artefacts by default and agents pay to fix them, while enforcement at merge is inconsistent. U1: the CLI signs or exempts its own commits; decide per-commit vs squash-result signing.
- **A2. Model id in trailers.** #8021's runner rewrote all 6 commits by force-with-lease solely to change the trailer, which changed every SHA. Assessment: rework for a convention whose benefit belongs at the source (the trailer template). U1.
- **A3. Changelog fragments; version bump on any __init__.py edit.** Fragments get written for internal test realignments. Assessment: an over-broad trigger (H5). U2.
- **A4. Terminology guard.** Cheap and legitimate. A counterexample.
- **A5. Formatter ratchet.** Per-file `--force-exclude` quirk (#5301): a tooling quirk turned into an agent obligation. U2.
- **A6. Diff-cover ≥ 90%.** Pushes narrow helper extraction plus focused tests. H2 candidate.
- **A7. Complexity ceiling 15.** Helpers are extracted to stay under it, which spreads the code without simplifying it. H2/H3 candidate.
- **A8. Per-PR Sonar.** The token returns 403 (#8012), yet runners still explain the result. Vestigial while broken. U2.
- **A9. Repository and environment settings.** The events service-release environment lets admins bypass and does not prevent self-review, so the release-protection audit is red every day. Normalised red / alarm fatigue. U1: operator decision.
- **A10. Events runner pool.** Blacksmith jobs are not picked up, so the main CI never goes green. Not a guard problem, but the guards turn it into a hard stop. Record who can accept it.
- **A11. Architectural absence gates and AST pins** (test_no_retired_subsystems, test_single_rollback_authority). Mostly they encode intended boundaries. Legitimate; do not over-classify them.
- **A12. #7989-misaligned tests** (#8000/#8002/#8004). Global subprocess doubles and hand-built .git/worktrees encoded git internals instead of behaviour, and kept the nightly red for days. Good H3 E4 case. Fixed by #8021. U1: guard against fake-git doubles.

## 4. Cross-cutting mechanisms

Hypothesised loop (H6, not established): incident → new guard or axis → residuals + strict xfail → escape hatch (attestation flag or opt-out env) → docs and CLAUDE.md growth → agents read everything as obligatory → ritual artefacts and rewrites → SHA churn, re-authorisation and re-verification → friction and delayed signal → incident.

Links I observed:
- incident → guard: the consolidation axes;
- escape hatch: the attestation flags;
- docs growth: the size of CLAUDE.md;
- rewrites: re-signing and trailer rewrites;
- SHA churn: #8021.

Not shown: that the friction feeds back into new incidents.

A separate mechanism, the opposite of Goodhart: guards placed at the wrong boundary. Nightly-only checks (security, the spawn ceiling, out-of-matrix directories) let defects reach main and then generate remediation work. That is under-enforcement at the PR combined with over-enforcement at landing.

## 5. Where strictness helped (counterexamples)

- The spawn ceiling caught a 67% git-spawn regression (#8003).
- Origin and compare-and-swap discipline prevented #4996-class silent overwrites.
- Holding #8008 while it was stacked on the stale #7967 avoided landing stale commits.
- The operator rejected #8009 option A ("a warning alone is not containment"): strict and correct.

## 6. Recommendations for the operator's consideration (none dispatched)

1. U1: sign at source. The CLI's Op-close commits are signed or carry a recognised tool exemption. Decide the merge-time signing rule (per commit vs squash result) and apply it equally to auto-merge.
2. U1: fix the default commit trailer template, so nobody rewrites history for it.
3. U1: a severity vocabulary. Every governance rule states must/should/may, its remediation, and who may waive it. Start with review cadence, red-first, test-evidence size, changelog fragments and the origin-check `warn` mode.
4. U1: content-based landing authorisation. Authorise a tree, or a head equivalent under range-diff, so a re-sign-only or trailer-only rewrite does not void it. Or reduce guard-driven rewrites.
5. U2: move nightly-only ceilings to path-matched PR checks; #8023 is the template.
6. U2: fix or silence vestigial reds: the Sonar token, and the events release-protection audit (an operator setting).
7. U3: a consolidation axis inventory that maps each axis to its guarantee, its overlaps and its residuals. This is the most likely site of compensatory complexity accumulation.
8. U4: CLAUDE.md size. Move refusal-code narratives to docs and keep obligations and pointers.

## 7. Caveats

- I am a participant who enforced several of these rules myself (the READY rule, named SHAs), which biases me towards noticing their cost.
- I have no frequency data. My sample is the PRs I dispatched.
- Runner motive is known only from what runners reported.
