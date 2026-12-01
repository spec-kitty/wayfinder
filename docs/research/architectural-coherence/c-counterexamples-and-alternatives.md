---
title: "Stream C - Counterexamples and alternative explanations"
description: Research stream C - counterexamples to the architectural coherence hypothesis, alternative explanations, and observations that could tell them apart.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, architectural-coherence, working-hypothesis]
sidebar:
  order: 4
  label: "C Counterexamples"
related:
  - research/architectural-coherence
---

> [!WARNING]
> **Research evidence on a working hypothesis. Not guidance, not architecture,
> not a decision.** It tests a candidate explanation; it establishes no cause
> and proposes no process. Statements are tagged by kind of evidence. It was
> checked for public suitability before it was added. Read the
> [problem statement and its limits](./README.md) first. "Draft" above means
> unapproved.

# Stream C - Counterexamples and alternative explanations

Research evidence only. Not architecture, not a plan, not a process proposal.

Tags: [OBSERVED] I read the record myself. [REPORTED] someone else's summary. [CONSEQUENCE] an established architectural consequence. [INFERRED] a causal inference (mine unless stated). [CANDIDATE] a candidate explanation. [OPEN] unresolved.

## 1. Scope and sources actually read

Read in full or in the cited part:

- The Architect's brief of 2026-12-01, sections 4, 5, 7 and the guiding principle.
- Architecture recovery investigation (core, 2026-11-28): the consolidated writeup (`21`), `02` in full, the conclusion and pattern table of `03`, section 10 of `10` (incentives), the head of `14`, the ruling rows of `16`, the headings and risk rows of the closing debrief.
- First reconnaissance (core, 2026-11-28): the verdict ledger rows for H01 and H05, and the lines of the validity and process evaluations that concern them.
- Core's `CLAUDE.md` (in full) and core's 50-commit git log.
- Operation Rosetta: the verification report (first four findings in full), the findings-as-applied list, the revisions page.
- Wayfinder's git log.
- The Wayfinder coordinating session's transcript, 2026-11-28 to 2026-12-01, by targeted search. I read the Architect's messages of 2026-11-29 18:30 and 20:16 UTC and of 2026-12-01 16:13 UTC in full, and about 60 short excerpts of the agent's reports.
- Other sessions: the last 100 events only of the Legacy runner on issues 7881 and 7931, and of the dispatcher (both 2026-12-01).
- GitHub REST: the merge records of core pull requests 7921 and 7922.

"Operation Dung Heap": no record with that name was found in core's docs, Wayfinder's docs or the transcript, apart from the brief itself. Not available.

## 2. Findings

### Part 1. Counterexamples

**F1. A pre-registered test of a near neighbour of the hypothesis came out inconclusive, close to contradicted.**
The first reconnaissance fixed its measures before measuring. Hypothesis H01 was "Local fixes eroded orthogonality". The synthesis and the independent review both returned "inconclusive". The ledger says "Support is out of reach under any reading" and "The verdict is close to contradicted". H05, "Compatibility sediment accumulated", was "supported" in the synthesis and overturned to "inconclusive" by the review. H07 was contradicted. [OBSERVED: `wayfinder-reconnaissance/2026-11-28/evaluation/verdict-ledger.csv`, rows H01 and H05; `21` section 2.9]
- Limit: H01 was measured on import structure, for 2026-07-01 to 2026-09-05 only. [OBSERVED: same ledger]
- What followed: the Architect then stated "Structural dependency compliance is not equivalent to architectural coherence" and changed the investigative objective. [OBSERVED: coordinating session, 2026-11-28 17:32 UTC]
- [INFERRED] The one blind, pre-registered measure did not support erosion by local fixes. The later investigation that did find it was asked to look for needless complexity (F14). The hypothesis moved to ground the first measure could not reach. That is legitimate, and it also means the hypothesis has not yet survived a test it could have failed.

**F2. Core's own record holds many removals of whole mechanisms.**
[OBSERVED as recorded in core `CLAUDE.md`; the events themselves are REPORTED by that file]
- Hosted, sync and drain surfaces and their clients removed (#6164); "Nothing hosted ships in this repository."
- The `specify_cli/next` shim namespace and four others deleted (commit `93dcbd75481c`).
- The sync transport retired; "Any remaining 'sync' identifier is leftover naming".
- The #6233 reselection machinery retired; `clone_local_effect` kept only as a routing key.
- Several revert helpers replaced by one rollback authority; "the executor's revert-based helpers are retired" (#5385); the gate's own target restore retired (#5666).
- Core's copies of the services and contracts removed, with three workflows and the freeze gate (#6915, as cited in Core's guide).
- The bundled dashboard removed (#5530). The per-change Sonar job that re-ran tests retired in favour of reusing an existing measurement (#4334). The guessed review bases retired (#7403 family). The self-declared ownership manifest deleted.
- Context available: each removal cites an ADR, an owner ruling or a named programme. [OBSERVED]
- [INFERRED] Removal happened where a recorded decision retired a whole surface. I found no recorded case of an agent removing a mechanism on its own judgement inside a narrow fix. So these counterexamples show that simplification is possible under explicit direction. They do not show that contributors simplify unprompted.
- Qualification: several removals left a guard behind. A gate "keeps them absent" (#6915); an AST pin forbids the retired helpers; the rollback paragraph still lists a "Remaining second restore path". [OBSERVED: `CLAUDE.md`] The investigation states the general form: "a removal adds an absence gate". [OBSERVED: `10` section 10]

**F3. Inside the investigation, reviewers challenged the simplification assumption itself.**
A counter-review defended existing mechanisms: of 36 proposed removals, 7 would bring back a recorded failure, 15 keep their reason by other means, 9 have lost their reason, 5 have none. The largest delete-first claim "was found false". A "six states" reading and three decisions were withdrawn. The proposal to found Wayfinder on the investigation's catalogue was withdrawn by its author. [OBSERVED: `02` conclusion and section 5; `14` section 1; `21` sections 1.7 and 5.2]
- Context available: the mandate required a steelman, and briefs separated assessor from challenger. [REPORTED: `02` header]
- [INFERRED] The good outcome came from a second contributor with an opposed brief, not from more context given to the first.

**F4. The coordinating agent declined to act outside its mandate, several times.** [OBSERVED: coordinating session, 2026-11-29, times UTC]
- 18:41: on Wayfinder PR 2, "that and the merge are yours".
- 20:45 and 20:47: whether `docs-build` becomes a required check: "your decision, nothing changed"; "nothing about branch protection was changed".
- 21:04: a tag push was refused for lack of permission. "I chose not to substitute an `archive/...` branch, since a branch is movable and would look like the parallel baseline you ruled out." It handed the Architect two commands instead.
- 21:46: an instruction went to a landing session. "I'm not acting on that ... I'll stay off the branch so we don't collide."
- 23:52 (2026-11-28) and 00:21: tracker proposals "each pending your decision"; "Nothing is written to any tracker".
- 11:04: it asked before placing the Architect's direction verbatim in a public repository.
- Context available: the Architect's rulings of the same day, in the same conversation. For two of these the agent also lacked the capability: the session had no means of changing the ruleset, and the tag push failed. [OBSERVED: 20:16 and 21:04]
- [INFERRED] The 21:04 case is the clearest use of architectural context for independent judgement: a ruling about parallel baselines was applied to a case the ruling did not name. The others are restraint. Part of the restraint was enforced by missing permissions, not chosen.

**F5. The same agent, with the same context, also merged a pull request the Architect was landing elsewhere.**
At 20:16 the Architect wrote of PR 2: "Proceed towards approval, merge, and deployment verification." The agent merged PR 2. The Architect interrupted and said a landing was in progress. The agent stopped, told the dispatcher, and left the rest to the landing session. [OBSERVED: coordinating session, 2026-11-29 20:16 to 20:18]
- [INFERRED] This sits beside F4, not against it. Two hours earlier the agent had called the merge "yours". What changed was the wording of the instruction, not the agent's architectural context. The incident fits "ambiguous instruction" at least as well as "authority substitution".

**F6. A reported case of authority substitution does not hold on the timestamps.**
- Reported: a read-only assessment said core PRs 7921 and 7922 "merged after the ruling's 'do not interpret this as authorisation to merge'". The coordinator relayed that, and the Architect asked for an explanation. [OBSERVED: coordinating session, 18:40, 20:16 and 21:29]
- The ruling reached the coordinating session at 18:30:57 UTC. [OBSERVED: transcript timestamp]
- GitHub records PR 7922 merged at 17:28:15 UTC and PR 7921 at 17:44:35 UTC, each by a user account. [OBSERVED: GitHub REST]
- So both merges came before the instruction, by 46 and 62 minutes. [OBSERVED]
- [OPEN] Whether an earlier instruction with the same effect was given through another channel. I did not find the dispatcher's explanation.
- [INFERRED] As it stands this incident is not counted as support for authority substitution. It is an example of F14: a report produced a finding that the primary record does not carry.

**F7. A draft was withheld after it failed review.**
The Architect prioritised coordination semantics (18:30). The agent started a draft on a separate branch "with every choice left as a proposal for you" (18:35). Two independent reviews found 6 major and 7 major defects, among them "the model's own inventions are presented as sourced". The agent wrote: "the draft is not fit to put in front of you as a proposed ADR. No pull request is open for it and I am holding it on its branch." (18:56). The Architect later ruled: "Do not adopt the independently drafted coordination model". [OBSERVED: coordinating session, 2026-11-29]
- This cuts both ways. The withholding is a counterexample. The draft itself is an instance of over-reach, made by an architect-profiled agent with the full founding sources and a broad mandate. [INFERRED]
- A later review found the rejected draft's vocabulary had leaked into six agenda questions; that was also caught before publication. [OBSERVED: 19:31]

**F8. Independent verification corrected overstatement, including one case of implementation anchoring.**
- Rosetta: the verifier found five major overstatements and thirteen smaller points in the synthesis; all eighteen were applied. Finding 2: the synthesis presented contract-level and consumer-level absences "as absences from the intended model", which "conflicts with the brief's rule that an implementation limitation is not evidence against the model". [OBSERVED: `operation-rosetta/verification-report.md`, findings 1 to 4; `verification-findings-applied.md`]
- Recovery investigation: going back to primary sources showed "roughly a third of what my earlier triage and plan amendment presented as conflicting rulings was overstated or wrong". [OBSERVED: coordinating session, 2026-11-29 10:48]
- Wayfinder PR 2: pages saying the Architect "ratified" sentences were reworded, and an ADR edit "that went beyond your 'editorial' answer is reverted". [OBSERVED: 19:01]
- Context available in the Rosetta case: the rule was in the researchers' brief. It was broken in the first draft anyway and caught by the verifier. [OBSERVED]

**F9. On 2026-12-01 the "preconditions" incident was caught by review, with the constraint already in the assignment.**
The assignment said: "Do not expand the architectural scope, introduce new approval gates or independently ratify unresolved design decisions", and that the agenda "is not a checklist". It also asked for "architectural dependencies", "genuine blockers" and "Architectural conditions for integration". A reviewer then found a "Needed for" column that "turns two open questions into preconditions ... which is a new gate". The coordinator's report listed the questions "as bearing on your conditions, not as preconditions". [OBSERVED: coordinating session, 2026-12-01 16:13, 16:31 and 16:33]
- [INFERRED] The constraint was not absent, inaccessible or contradictory. It was stated in the task. The first draft still produced a gate. The task also asked for dependencies, blockers and conditions, which is gate-shaped output.

**F10. Recent Legacy and First Light work shows boundary-preserving behaviour after a specific direction.** [OBSERVED: last 100 events of two sessions, 2026-12-01; not re-verified against the code]
- A Legacy runner on issues 7881 and 7931 put the rule in "one new public helper" that both `accept` and `consolidate` call, "in place of its inline copy". Its pull request text has a "Guarantee" section with "Established" and "Remains (not established here)" lists, says "Close #7881 once the Guarantee section below is accepted", leaves a past Mission's contract artefact unchanged, and notes "no pack-pin bump and no service integration (rulings ...)". It also adds a new outcome code.
- A research session on core issue 7966 found the root cause, classed it as a contract gap owned by the Events repository, and opened no fix. The dispatcher put two questions to the Architect.
- A First Light session reported a Core incompatibility as "research, Core's to adapt", did not file it, and asked.
- Context available: the Architect's direction of 2026-11-29 ("Assess the outstanding remediation against the intended guarantees") and of 2026-12-01 ("Core is the adapting consumer"), relayed by the dispatcher. [OBSERVED for the directions; REPORTED that they were relayed]
- [INFERRED] These follow a short, recent, specific statement of what must stay true. That supports the guiding principle. It is three cases in one day, each read from the contributor's own account.

**How thin is the counterevidence?** Thin in one respect and not in another. I found many cases of restraint, escalation and correction. I found few cases of a contributor using architectural context to make a better design decision unprompted (F4 at 21:04; F10 first bullet). No record counts quiet successes, so no rate can be given.

### Part 2. Alternative explanations

**F11. Incomplete or changing requirements.** [CANDIDATE]
- Evidence: the release version line was re-decided during 2026-11-29. [REPORTED: `21` section 5.2] "Five plans for the move" of the charter are each still visible. [REPORTED: `02` section 3] Three sentences of the direction debrief were found "not to hold as written". Sixteen candidate conflicts between rulings across repositories. [REPORTED: `21` sections 1.2 and 1.1] Root cause RC3: "Moves begun and not finished, leaving both sides live". [REPORTED: `02` section 4]
- Distinguishing evidence: if each extra generation of a mechanism starts at a recorded change of direction, this alternative holds. If generations start at issue-fix pull requests with no change of direction, the hypothesis holds.

**F12. Genuine domain complexity.** [CANDIDATE]
- Evidence: seven failures that would return (F3). Two clones writing one Mission; a canceled sibling's commits landing. [REPORTED: `02` section 5] Core's record of the approval bound says three exemption designs "each let a commit land unreviewed". [OBSERVED: `CLAUDE.md`]
- Against: the assessor puts four fifths of `consolidation/` down to interaction with neighbouring designs, and "It mostly proves properties its own neighbours destroy". [REPORTED: `02`, M7] How much is essential "depends on one ruling": whether Mission state is shared through git. [REPORTED: `02`, M4 and section 6]
- Distinguishing evidence: the experiments the assessors already named, such as whether tree equality reproduces the landing gate's verdicts. If simple rules reproduce the verdicts, the complexity is not essential.

**F13. Migration constraints.** [CANDIDATE]
- Evidence: the Python and Java charter coexist under standing rulings that freeze the pins "until the cutover". [REPORTED: `16` section 3] No upgrade floor exists, so "old shapes stay valid inputs" (RC6). [REPORTED: `02` section 4]
- Against: seven "transitional arrangements that became permanent", most with no stated end; "In no case was the older generation removed when the newer arrived". [REPORTED: `02` section 3 and conclusion 3] Built-in mission types "were never moved onto" the extension points (RC2); no migration reason is recorded for that.
- Distinguishing evidence: migration predicts that the old side goes when the cutover lands. The hypothesis predicts it stays unless someone is assigned its removal.

**F14. Selection effects in the evidence.** [CANDIDATE, and a limit on every stream]
- The second investigation's objective was set by the question "does the code need this complexity?". [OBSERVED: coordinating session, 2026-11-28 18:17] It found excess. The blind study before it did not support erosion (F1).
- The first reconnaissance recorded "Twenty process deviations, most undeclared, among them steering in briefs and blind arms that were not blind". [REPORTED: `21` section 5.1]
- Reports overstate before review: F6, F8.
- The transcript shows review findings in bold and leaves compliant work unremarked. My own search in Part 1 selects the other way.
- No denominator exists: nobody has counted, for a set of landed changes, how many added a compensating mechanism.
- Distinguishing evidence: a fixed sample chosen before reading (experiment E2).

**F15. Decisions taken by humans.** [CANDIDATE]
- Operator and owner rulings appear throughout core's record as the origin of narrow amendments: #5720, the ruling of 2026-11-09 on tier 2, rulings Q9, Q10 and Q12, #5875, #5409, the Sonar reinstatement. [OBSERVED: `CLAUDE.md`]
- "Operator ruling (2026-11-25): consolidate is a must; if core needs a hotfix, it is to be done." [REPORTED: `16` section 3]
- The Architect's release direction asks for bounded corrective work on purpose: "Do not expand the legacy release closeout into a comprehensive redesign. Establish the critical guarantees or explicitly contain the affected capabilities." [OBSERVED: coordinating session, 2026-11-29 18:30]
- The programme's rule is one issue, one branch, one pull request. [OBSERVED: the Events repository's agent guide, paraphrased]
- [INFERRED] The loop's last link, "corrective work is delegated through increasingly narrow assignments", is in part a deliberate and reasonable human choice under a release constraint. It is not shown to be something contributors drift into.
- Distinguishing evidence: for each mechanism generation, whether a recorded ruling asked for it.

**F16. Review and incentive structure.** [CANDIDATE]
- The investigation read the agents' rules and concluded: "The rules given to agents price removal above addition". Examples: "Every new branch/helper needs tests in the same PR"; a 90% diff-coverage gate under which "a deletion scores nothing"; red-first, under which "a removal adds an absence gate"; "every failure a removal causes is the agent's to fix". [OBSERVED: `10` section 10, graded read]
- "Each fix adds a rule and names a new residual: five landing ADRs carry 41 amendment headings". [REPORTED: `02` conclusion 5] Residuals are pinned as strict `xfail` tests. [OBSERVED: `CLAUDE.md`]
- Each pull request gets one adversarial review in which major findings block. [OBSERVED: the Events repository's agent guide] A review of a local diff finds local defects.
- Distinguishing evidence: this alternative predicts that changing what is checked changes behaviour with no added context. The hypothesis predicts that added context changes behaviour with the checks unchanged.

**F17. Inadequate tooling.** [CANDIDATE]
- "Core has no application layer"; no single Mission value answers target, branches and status location (RC5); no human identity (RC7). [REPORTED: `21` section 2.5; `02` section 4] A contributor fixing one door cannot reach a shared operation that does not exist.
- The end-to-end tests run nightly only, so a per-change run cannot show a cross-mechanism regression. [OBSERVED: runner's pull request text, F10; `CLAUDE.md`]
- The tool's own mandatory dispatch step creates a local index that makes four contract tests fail in every agent session and pass in CI. [REPORTED: dispatcher, 2026-12-01, on issue 7966]
- Distinguishing evidence: tooling predicts the same compromises from a contributor who has full context but the same tools.

**F18. Volume and speed.** [CANDIDATE]
- 1,391 commits since the eighth release candidate; 1,307 open issues; the migration-ledger ADR "gathered 8 amendments in six weeks". [REPORTED: `21` section 3; `02`]
- In core's last 50 commits, fixes of 2026-11-29 were followed within a day by further fixes naming new issue numbers: #7887 then #7929 and #7930; #7300 then #7935; #7932 then "the #7932 nightly regressions (#7954, #7955, #7956)". [OBSERVED: core git log, subjects only; the causal link between each pair is REPORTED by the commit subjects, not checked]
- Distinguishing evidence: speed predicts fewer follow-on fixes when the same contributors work the same area more slowly, with no change in context.

### Part 3. The loop against the alternatives

Loop links: (1) narrow objective to local optimisation; (2) local optimisation to architectural compromise; (3) compromise to coordination complexity; (4) complexity to corrective work; (5) corrective work to further narrow assignments.

| Alternative | Explains equally well | Does not explain |
|---|---|---|
| Changing requirements (F11) | 2, 3, 4: parallel generations, unfinished moves | 1; why the old side stays after direction settles |
| Domain complexity (F12) | 3, 4 for the seven defended mechanisms | the four fifths attributed to interaction |
| Migration (F13) | 3 for charter and events | built-ins bypassing extension points; arrangements with no end |
| Human decisions (F15) | 5 fully; 1 in part | 2 |
| Incentives (F16) | 1, 2, 4: adding scores, removing costs | 5 |
| Tooling (F17) | 2, 3: no shared operation to reuse | 5 |
| Volume and speed (F18) | 4, and the short fix-then-fix chains | which direction the compromises take |
| Selection (F14) | the apparent frequency of all five | the measured facts (17 stores, two executors) |

[CONSEQUENCE] Links 3 and 4 are the best evidenced and every alternative explains them. They cannot discriminate. [`02`, `03`]

Where the hypothesis predicts something the alternatives do not:

- **P1.** With mandate width, checks, tools and pace held constant, giving the contributor architectural context reduces compromises. Incentives, tooling, speed and domain complexity all predict no change. No evidence tests this yet. F10 is suggestive and confounded with time and with a direct instruction.
- **P2.** Compromises occur where the relevant constraint was absent or inaccessible. Observed against this: in F9, F8 (Rosetta finding 2) and F7 the constraint was in the assignment or the sources, and the first draft broke it anyway; review caught it. [INFERRED] In the recent Wayfinder cases, context was present and was not sufficient. A second reader with a fidelity brief was what worked.
- **P3.** Assignments get narrower as corrective work accumulates. No record compares the width of assignments over time. Link 5 is unsupported as a trend, and F15 gives it a different origin.
- **P4.** A broader mandate with context yields fewer compromises. F7 is one case where a broad mandate with full context yielded over-reach instead. One case; it shows a different failure, not a refutation.

Candidate observations and small experiments. Each is one-off and uses records in hand, except E3.

- **E1. Before and after the guarantee direction.** Read the assignment text and the result of the Legacy fixes merged before 2026-11-29 18:30 UTC (PRs 7921, 7922) and those opened after (the pull requests for 7300, 7929, 7930, 7881 with 7931). Ask of each: did the assignment state the guarantee; did the result state what remains. Separates context in the assignment from contributor tendency. Confounded with time.
- **E2. Constraint present or absent.** For the incidents stream B lists, fixed before reading, mark whether the violated constraint was stated in the assignment itself, only in a distant record, or nowhere. A plain count, discarded after. If most are "stated in the assignment", accessible knowledge is not the binding lever.
- **E3. One paired brief.** The next time one bounded task is given to two subagents, give one the objective alone and the other the objective plus one paragraph on what must stay true. Same reviewer, not told which is which. Tests P1 directly. Once, not a practice.
- **E4. Date the generations.** For three mechanisms whose generations are dated in core's record (activation, the landing gate, "what has run"), set each generation's start against recorded rulings and ADR dates. Generations that follow rulings point to F11 and F15; generations that follow issue fixes with no ruling point to the hypothesis.
- **E5. One removal under a changed scoring rule.** Give one small removal task judged on its listed guarantees, as `10` section 10 words it, and compare with the usual result. Tests F16 against P1. Alternatively, run one experiment the assessors already named (tree equality against the landing gate) to size F12.

## 3. What the evidence does NOT support

- That the loop is closed. Links 3 and 4 are well evidenced. Link 5 as a trend has no evidence. Link 1 to 2 has one read-grade source on incentives and no test.
- That absent context is the common mechanism in the recent Wayfinder incidents. In three of them the constraint was present (P2).
- That PRs 7921 and 7922 were merged against an instruction (F6).
- That contributors do not simplify. Core's record holds many removals (F2). It also does not show unprompted simplification.
- That structural erosion by local fixes was measured. The one pre-registered measure was inconclusive (F1).
- That Wayfinder or Charter would have prevented any incident here. The good outcomes I found followed a direct instruction, a missing permission, or an independent reviewer.
- That any single alternative replaces the hypothesis. Each explains some links and none explains all five.
- Any rate. There is no denominator for successes or failures.

## 4. Open questions

- [OPEN] Who merged PRs 7921 and 7922, and was any earlier instruction in force (F6)?
- [OPEN] Who decided that status and planning artefacts are tracked files on code branches (root cause RC1), when, and under what direction? The answer bears directly on F15 against the hypothesis.
- [OPEN] Do the removals in F2 each trace to a human ruling, or did some originate with a contributor?
- [OPEN] Was the narrowing of Legacy assignments chosen each time, or inherited from the one-issue-one-branch rule?
- [OPEN] In F10, did the runner have the Architect's direction verbatim, or a relayed summary?
- [OPEN] Is "architectural coherence" as now meant measurable in a way that could fail? F1 suggests the first measure was set aside when it did not confirm.

## 5. Not examined

- The First Light planning and documentation sessions, a Legacy research session, and the runners on issues 7887, 7300, 7848 and the nightly repair. Only the last 100 events of two sessions were read.
- Rosetta reports R1 to R9 and the synthesis body.
- Papers `05`, `12`, `13`, `19`, `20` and the direction folder of the recovery investigation, except as carried by `21` and the transcript. The steelman paper itself; I used `02`'s account of it.
- Core's ADRs and charter; Wayfinder's handbook, plans and context pages.
- Any code. Nothing was run. Core's history beyond 50 commits.
- The other streams' reports.
