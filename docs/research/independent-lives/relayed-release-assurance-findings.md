---
title: "Relayed findings of the release-assurance investigation"
description: Findings relayed on 2026-12-07 by the session that wrote Core's unpublished release-assurance reports, paraphrased for a public page and not checkable by readers.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, independent-lives, research-evidence, relayed]
sidebar:
  order: 8
related:
  - research/independent-lives
---

> [!WARNING]
> **Research evidence, relayed. Not guidance and not architecture.** Read the
> [evidence limitations](./README.md#evidence-limitations) first.
>
> **What this is.** The commission cites a separate release-assurance
> investigation of Core ("Operation Legacy": three reports called L0, L1 and
> L2, a release-cut plan and a release checklist). Those reports are
> unpublished and are not in any repository. On the Architect's decision of 7
> December 2026 the coordinating session asked the session that wrote them to
> relay the relevant findings for citation here as an unpublished report.
> This page is that relay: the writer's own paraphrase, made for a public
> page, lightly reformatted. No text of the reports is reproduced.
>
> **How far to trust it.** A reader cannot check these findings against the
> reports. The writer marked each item as read or run by them (**OBS**),
> inferred (**INF**) or hypothesis (**HYP**), and asked that anything which
> cannot be cross-checked against the public issues and commits be left out
> or softened. The researchers of this dossier did not read the reports.
> Where a work-package report verifies an item independently, it says so
> there.

# Relayed findings of the release-assurance investigation

## Baselines and limits stated by the writer

- Core `main`: L0 at `d7daaf3f`; L1 at `5b8f2318`; L2, the release-cut plan and
  the checklist at `538f41cf`.
- The writer did **not** look at `main` after `538f41cf` and verified no later
  state. They did not investigate #8009, #8010, #8011 or #7944 and relayed
  nothing on them.
- Line numbers refer to the stated baseline.

## Three guarantees the investigation defined (its own, in L1)

| | Guarantee, as relayed |
|---|---|
| G1 | No consolidate run (fresh, resumed, aborted or rolled back, or through the orchestrator interface) deletes, rewrites or strands committed coordination-branch work, or exits successfully while doing so. Where it cannot preserve the work, it refuses with an accurate message and a working recovery. |
| G2 | For a Mission with a fully cancelled lane, including one that a live lane depends on, a real `accept` (default and pull-request mode) followed by a real `consolidate` lands exactly the approved work, exits successfully and keeps the recovery references. Any refusal names a recovery that works. |
| G4 | Landing Mission A never creates, modifies or deletes Mission B's records by any route. Where a change cannot be avoided, the run refuses before a successful exit and rolls back. |

These are that investigation's working guarantees. They are not Wayfinder
expectations and are not in its registers.

## 1. #7300 and the two defects called D1 and D2 (guarantee G1)

**Intended workflow.** A Mission that uses a coordination branch is
consolidated while other actors may still commit status or notes to that
branch. The run lands the lanes, projects bookkeeping, then tears the
coordination branch down.

**What happened (OBS, code at `d7daaf3f`).** The run read the coordination tip
*after* integration without checking it, and used it as the base of the first
run's window. A commit made on the coordination branch during the merge was
therefore deleted at teardown, with a successful exit. The pull request's text
reports that a resumed run already refused the same case.

**Mechanism and assumption (INF).** It assumed the coordination state after
integration was entirely produced or accounted for by this run: no concurrent
writer.

**Fix (OBS).** Pull request #7932, merged 2026-11-29 (`44205daa` and three
earlier commits). The window now starts at a coordination tip read before
integration, and foreign commits made before landing are contained by a
refusal. Seven tests with real Git and the real command line reproduced the
loss on the pre-fix code.

**Residual #7935 (OBS, open at `538f41cf`).** Per-version proof covers only the
status event log; other paths are judged at the tip only.

**D1 (OBS at `5b8f2318` and `538f41cf`).** The new containment refusal cannot
be cleared by either recovery it prints. A working sequence exists and was
executed to a successful exit. A corrected text was only prototyped; its
status on `main` is unknown to the writer.

**D2 (OBS).** After a containment refusal, an unrelated commit lands on the
target, then a plain abort. The rollback moves the coordination branch back
past the foreign commit. At `5b8f2318` that commit survived only under a
bookkeeping reference, which the output did not name. After the later fix for
#7956 (`538f41cf`), the teardown refusal clears that reference, so the commit
is reachable from no reference, only the reflog, and is still not named.
**INF:** the rollback assumes every move after its snapshot either belongs to
the run or is safe to overwrite; its own comment documents the residual. The
writer corrected an earlier conclusion of their own: routing reference
deletion through the shared destructive-operation guard would not fix D2,
because the loss happens in the restore while the branch still holds the
commit. A smallest fix was prototyped; its status on `main` is unknown to the
writer.

**#7954, #7955, #7956 (pull request #7959, `538f41cf`; OBS).** #7955 was a
test-fixture problem, which the writer's earlier report had wrongly called a
product regression. #7954 changed no behaviour. #7956 is a behaviour fix, with
the D2 side effect above.

## 2. #8009

Not investigated by the writer. Nothing relayed.

## 3. #7881, #7931, #7941 (guarantee G2)

**#7881 (OBS).** At `d7daaf3f` the fix was to the forecast only (pull request
#7921). The one real-run test faked `accept` by deleting a branch, under
mocked preflights. At `5b8f2318` a real `accept` then `consolidate` on that
shape exits successfully.

**#7931 (OBS, reproduced at `5b8f2318` and `538f41cf`).** Default `accept`
behaves like pull-request mode whenever any remote exists. It deletes a fully
cancelled lane that a live lane depends on. `consolidate` then refuses, and
both printed remedies fail. Root cause: the lane-tip reference is already
cleared when the lane's own work packages all become terminal, by a hook
whose docstring assumes the guard against destroyed lanes is the reference's
only consumer. The only working recovery was re-running a line that `accept`
had printed to the terminal, which is not a durable record.

**#7941 (OBS, at an earlier head and then a rebased draft).** It keeps such a
lane. Its end-to-end tests run the real commands and take some shortcuts.
Residuals the writer listed: a cancelled commit inherited by the dependent
lane still refuses, with a recovery that works; the workspace prune command
can still remove such a lane (**INF**); `accept` can remove an approved lane
that the pull request's head carries; the printed lane-tip remedy text is
still wrong.

## 4. Retained references and artefact retirement (L2; OBS at `538f41cf` unless marked)

**The shared rule asks one question.** Core's destructive-operation guard asks
whether commits or files that exist nowhere else would be lost. It does not
ask whether a live consumer still needs the artefact: a dependent lane, an
unsettled consolidation record, or a recovery command that names it.

**Which deletions go through that guard.**

| Artefact | Deleters counted | Through the guard |
|---|---|---|
| Lane branches | 5 | 5 |
| Lane worktrees | 5, and 3 minor | all |
| Coordination worktree | 7 | 7 (a clean-tree check only) |
| Mission or coordination branch | 6 | 4 |
| Coordination marker | 4 | 0 |
| Lane-tip reference | 4 | 0 |
| Landed-coordination reference | 4 | 0 |
| Auto-rebase records | 2 | 0 |
| Consolidation state record | 6 call sites | 0 |

The bookkeeping references are removed by an unconditional delete, with no
expected value and no check.

**Retired while still needed, confirmed on both sides (OBS).**

- The cancel hook and the pull-request-mode accept cleanup, against the
  cancelled-dependency refusal and its remedy (this is #7931).
- Rollback and the teardown refusal clearing the landed-coordination
  reference, against the operator's only route to a foreign commit and
  against archive reclaim (this is D2).
- A retained set of references against the reclaim proof (#7956); the fix
  covers only a proven window.
- The orchestrator interface deleting the Mission or coordination branch,
  never recording the landed reference, and leaving the worktree and marker
  behind.
- An abort clearing the consolidation state record after printing
  recreation hints, when that record is the only stored copy of the commit
  identifiers.

**Inferred only (INF).** Six further cases, among them: the workspace prune
command has no check for dependent lanes; approval stamps point at lane
commits that a squash makes unreachable.

**INF.** Extending the guard's existing uniqueness question to bookkeeping
references would fix neither #7931 (the content is not unique: the dependent
lane carries it) nor D2. A "no live consumer" condition would be needed for
the #7931 family.

**Related (OBS).** The upgrade command commits on whatever branch is checked
out, including a Mission branch or a lane. Consolidate then refuses, which
fails closed. Upgrading inside the coordination worktree gives a refusal
whose printed recovery does not work.

## 5. The "repair treadmill"

The term is not the writer's. It came from the commission they were given,
which asked them to seek counterexamples to a "repair-treadmill hypothesis".
Their finding was **mixed**. The counts below are the writer's, over
2026-10-06 to the 2026-12-01 baseline; this dossier did not recount them.

**For it (OBS or reported).**

- 28 chains in which a fix is followed by a defect, 22 of them in November.
- Each of the four large integrity landings in November was followed by a red
  nightly run.
- Each fix is cited by two to five later issues. The writer calls this an
  upper bound: it counts citations, not proven causation.
- The consolidation backlog was flat over the window (108 opened, 100
  closed).
- The consolidation source grew from about 22,500 to about 38,600 lines.
- Amendment headings in the core landing ADRs grew from 3 to 25.

**Against it (OBS).**

- Highest-severity consolidation intake fell month on month: 31 in September,
  14 in October, 2 in November, none open at `538f41cf`.
- The nightly run on `538f41cf` passed every job, the first fully green run in
  some weeks.
- Of ten failure classes in eight consecutive nightly runs, four needed a
  product fix, and those were plainly ordinary bugs (a contract field, path
  handling on one operating system, a process-spawn budget, upgrade
  idempotence). The other six were not product defects: four were test
  infrastructure, one environmental, one an expected reproduction of a known
  defect.
- Several fixes had no later issue citing them.
- #7955 turned out to be fixture-only, and #7954 changed no behaviour.

**A confound the writer names (OBS).** Intake originating from quality
assurance fell from 119 to 38, and no regression sweep ran after 2026-10-08.
Part of the fall in severity may therefore be less searching, not fewer
defects.

## 6. The writer's view of the lifetime hypothesis (INF throughout)

**Where their evidence supports it.**

- #7931: a lane-tip's lifetime is tied to its own lane's work packages, but a
  dependent lane, the consolidation run and the recovery instructions all
  need it later.
- D2 and the original #7300: the coordination branch is treated as owned by
  one consolidation attempt, which ignores contributions made concurrently by
  other actors.
- Recovery data that lives only as long as one run's record.
- Upgrade commits: environment and tool changes attributed to a
  contribution's reviewed content.

**Where it does not.**

- The isolation residuals under G4 (#7887, #7929, #7930): a landing can still
  change another Mission's records, and the review range hides such changes.
  The writer calls this a defect of scoping by ownership, where checks
  enumerate file names instead of asking which Mission owns a path. It is not
  a lifetime problem.
- Forecast and orchestrator-interface drift: two implementations of one
  decision diverging.
- The process-spawn budget regressions.
- Most red nightly runs, which were test infrastructure.

**Strongest counterexample the writer knows.** #7887 with its follow-ups:
landing one Mission rewrote another Mission's status record through
auto-rebase and conflict resolution. Nothing outlived or outran anything; the
cause was the absence of a per-Mission ownership boundary on paths.

**A narrower formulation their evidence supports better (HYP).** Several
retirement defects come from each deleter defining an artefact's lifetime by
its original consumer, with no shared rule that asks whether any live consumer
still needs it.
