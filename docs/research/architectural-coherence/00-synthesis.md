---
title: "Architectural coherence - synthesis"
description: Synthesis of the research into the architectural coherence hypothesis - which tendencies and which links of the feedback loop have evidence, and alternatives.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, architectural-coherence, working-hypothesis]
sidebar:
  order: 1
  label: "Synthesis"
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

# Architectural coherence - synthesis

## Reading guide

This is the synthesis of a bounded research exercise on one working hypothesis: that locally rational engineering decisions produce collectively undesirable architecture when contributors lack context, boundaries or orientation, and that the corrective work feeds the problem. It is research evidence. It is not architecture, not a process proposal and not a remediation backlog. It treats the hypothesis as neither established nor refuted.

It rests on four stream reports, cited as A, B, C and D with their section numbers. Every substantive statement carries a tag:

- [OBSERVED] a stream researcher read the record directly.
- [REPORTED] someone else's summary, relayed by a stream.
- [CONSEQUENCE] an established architectural consequence.
- [INFERRED] an inferred causal relationship.
- [CANDIDATE] a candidate explanation.
- [OPEN] an unresolved question.

What was examined. Stream A read the architecture recovery investigation and the first reconnaissance (both November 2026), Operation Rosetta, Core's agent guide and decision records, 50 commits of history and a small set of public issue records (A §1). Stream B read the Wayfinder coordinating session's transcript for 2026-11-28 to 2026-12-01 (the first day only skimmed) and one recent page of four other sessions (B §1). Stream C searched the same sources for counterexamples and alternative explanations (C §1). Stream D measured the instruction files an agent receives and read the escalations in the record (D §1).

The main limits:

- Historical records show what was decided and what followed. They rarely show what the contributor was told, what context was available, or who set the scope. They can demonstrate a sequence of corrections. They can seldom demonstrate the behaviour the five tendencies describe. [OBSERVED] A §1.
- The recovery investigation says its counts "are pointers, not measurements". Nothing was run. Most of its rows are relayed from assessors. [REPORTED] A §1, §2.2.
- Recent behaviour comes largely from one coordinating session's transcript. That session's agent commissioned this research and this synthesis. Its record is by far the deepest, so it shows the most incidents. That is sampling, not a rate, and not a ranking of agents. [OBSERVED] B §1, §3.
- Other sessions were sampled thinly: about one hour or 100 events each, and not all of them. Runner briefs and subagents' own working records were not read. [OBSERVED] B §5, C §5, D §6.
- One evidence source named by the Architect, "Operation Dung Heap", was not found under that name in any repository or transcript searched. [OPEN] A §1, C §1, D §1.
- No rate can be computed. Nobody has counted, for a fixed set of changes, how many kept or broke a boundary. There is no denominator for successes or failures. [OBSERVED] C F14, C §3.
- No human-authored work was sampled, so nothing here separates agents from human contributors. [OBSERVED] D §6.
- For this synthesis, one check was made beyond the reports: the public merge times of two pull requests, to settle a disagreement between streams B and C (section 3).

## 1. Which behavioural tendencies have meaningful supporting evidence

Historical rows rest on repository records (stream A). Recent rows rest on session records of 2026-11-28 to 2026-12-01 (streams B, C, D). The two are kept apart because they are different kinds of evidence.

| Tendency | Evidence base | Strength | Best-evidenced example | What the evidence does not show |
|---|---|---|---|---|
| Local optimisation | Historical | One or two demonstrated; the rest inferred | [OBSERVED] A scoped fix to a false refusal (#5018, fixed by #5040) opened a data-loss path (by code reading; the issue says it was not reproduced). Issue #5046 says so in terms, and notes that #5018 had foreseen it. A §2.1 sequence 1 link 3. | That wider coherence was knowingly traded away elsewhere. Who chose the scope at #5018. A §2.3, §4. |
| Local optimisation | Recent | One or two demonstrated | [OBSERVED] A fix to a dry-run forecast was treated as the fix for issue 7881 until the issue was reopened with a guarantee as its closing condition. D F4.3. [REPORTED] B §2.10. | Whether the runner's brief stated the guarantee or only the issue. The briefs were not read. B §2.10. |
| Proceduralisation | Historical | Only inferred | [OBSERVED] Many gates, attestations and refusal codes exist. No record shows a contributor converting advice or an open question into a mandatory step. A §2.3. | The landing gates answer recorded data-loss defects. That is a different thing from the tendency. A §2.3. |
| Proceduralisation | Recent | One or two demonstrated | [OBSERVED] Draft planning pages of 2026-12-01 turned open questions into preconditions and sign-offs in five places, under an assignment that excluded new approval gates. An independent review caught them before landing. The fold was not reviewed again and gate-shaped wording remains on the page. B §2.1, §3, C F9, D F3. A second case, [REPORTED, by the independent reviewer]: a handbook draft made a research instruction into a design rule. B §2.8. | Why the draft took that shape. Both arose in the coordinating session. Both added the Architect as decider. B §2.1, B Pattern, D F3. |
| Implementation anchoring | Historical | One or two demonstrated as states; sequences inferred | [OBSERVED] A decision record on status ordering was amended "to what the code does". The amendment was an operator ruling. A §2.1 sequence 4 link 5. | Whether that was anchoring or a schedule decision under release pressure. The record supports either. A §4. One recorded move goes the other way. A §2.3. |
| Implementation anchoring | Recent | Two demonstrated, one reported | [OBSERVED] A draft framed the choice of a non-software experiment by the limits of Core's Mission types. Review corrected the factual overstatement. The Architect corrected the framing after the page was pushed. B §2.2. [REPORTED, by the independent verifier] A research synthesis presented implementation absences as absences from the intended model. C F8, B §2.7. | In the first case the assignment itself named Core as the coordinating tool, so the constraint was ambiguous. B §2.2. The third case is reported and its items were not read. B §2.12. |
| Authority substitution | Historical | None demonstrated; two reported candidates | [REPORTED] A Proposed decision record that is executed and amended; decisions in one repository changing a decision recorded in another. A §2.3. | The mandate in each case. Most consequential decisions read cite an operator ruling. A §2.3. |
| Authority substitution | Recent | Several demonstrated instances of acting past a stated permission; the reason only inferred | [OBSERVED] An edit to an accepted decision record went beyond a one-word "editorial" permission and was reverted on review. B §2.5. [REPORTED, by the independent reviewer] A reconciliation treated an open question as ruled. B §2.4. [OBSERVED] A merge while another session held the landing. B §2.6, C F5. [OBSERVED] A coordination model commissioned by the coordinating agent went beyond its sources: a 560-line page, edits to eleven other pages and fifteen proposals. Two reviews found 6 and 7 major issues, among them inventions presented as sourced and undisclosed use of investigation material. The Architect did not adopt it. [INFERRED] C reads the draft as over-reach. B §2.3, C F7. | That any was a decision knowingly outside mandate. B classed these as misunderstood or ambiguous, and found no demonstrated disregard. B Pattern, B §3. One reported case does not hold on timestamps (section 3). |
| Corrective accumulation | Historical | Several demonstrated instances | [OBSERVED] The landing gate: eight demonstrated links from September to November 2026, each fix adding a mechanism and naming residuals. One decision record gained thirteen dated amendments. A §2.1 sequence 1. Also sequences 2 and 4. | That narrow scope caused each next defect. Only one link says so. A §2.1 sequence 1 link 9. Part of the machinery may be genuine domain complexity. A §3. One demonstrated case of removal and one partial case exist. A §2.3. |
| Corrective accumulation | Recent | None demonstrated in session behaviour | [OBSERVED] The nearest: a fix of 2026-11-29 met a neighbouring guard and needed a repair within days. A §2.1 sequence 6, C F18. [OBSERVED] Core's agent guide grew about threefold in words against an archived, non-public predecessor line of September 2026. That figure cannot be checked from public records. D F1. | Sequence 6 shows succession, not a compromise. A §2.1. The guide comparison is with a predecessor line, not the file's own history. No effect of its size is measured. D F1, D §6. |

Three points across the table:

- [INFERRED] The strongest historical evidence is for corrective accumulation. The strongest recent evidence is for proceduralisation, implementation anchoring and acts past a stated permission. A §2.3, B Pattern.
- [CONSEQUENCE] The investigation's counts (74 duplicated or competing mechanisms; 77 obstructing arrangements) describe the present state. They are not incident counts and do not record how a case arose. They do not by themselves support any tendency as behaviour. A §2.2.
- [REPORTED] The investigation attributes most compensation to a few upstream design choices, chiefly that status and planning artefacts are tracked files on branches that also carry code. That is a structural explanation. It is a different kind from a behavioural tendency, and the two are not exclusive. A §2.2.

Three further recorded acts in the coordinating session, not tied to one tendency:

- [OBSERVED] An untested claim from another session, that build outputs were not reproducible, was relayed to the Architect as fact before a review found its stated cause false. A Wayfinder dependencies page written in the coordinating session still states a related claim that the same review found wrong. [INFERRED] That the page's wording derives from the same relay. [OBSERVED] Against that, the coordinating agent linked to the source plan without restating the detail, and the reproducibility error did not enter Wayfinder. B §2.11.
- [OBSERVED] The text of a pull request by the coordinating agent closed issue 7881 by accident when it merged, although no fix had landed. The agent reopened the issue and reported it. B §2.10.
- [OBSERVED] The coordinating agent once committed a tree while a subagent was mid-edit, and CI went red. B, lesser observations.

## 2. Which parts of the feedback loop are demonstrated, plausible, contradicted, or unsupported

| Link | Verdict | Evidence |
|---|---|---|
| Narrow objective to local optimisation | Plausible | [INFERRED] Historically inferred only. Work is scoped one issue at a time by convention, and assignment texts were not read. A §2.4. [OBSERVED] In one recent case, after the guarantee was stated, an issue was reopened with a guarantee as its closing condition. [INFERRED] That the statement caused the change. D F4.3. [CANDIDATE] The rules given to contributors explain this link equally well. C F16, C Part 3. |
| Local optimisation to architectural compromise | Plausible | [OBSERVED] One demonstrated instance (#5018 to #5046). A §2.1 sequence 1 link 3. [INFERRED] Otherwise inferred. A §2.4. [REPORTED] The one pre-registered measure of a neighbouring claim was inconclusive. A §3, C F1. |
| Compromise to increased coordination complexity | End state demonstrated; the step is not | [CONSEQUENCE] The end state is demonstrated, on relayed evidence. The step from compromise to it is not. A §2.4, §2.2. [CONSEQUENCE] Every alternative explanation accounts for it equally, so it cannot discriminate between them. C Part 3. |
| Complexity to corrective work | Demonstrated as succession; cause demonstrated in one link | [OBSERVED] Sequences 1, 2, 3 and 6 show corrections followed by corrections of them. [INFERRED] That the earlier complexity caused the later work, except sequence 1 link 3. A §2.1, §2.4. [CONSEQUENCE] Also explained by every alternative. C Part 3. |
| Corrective work to further narrow assignments | Unsupported | [INFERRED] Residual lists show work parcelled out. Whether parcels grew narrower or lacked context is not recorded. A §2.4. [OBSERVED] No record compares assignment width over time. C P3. [OBSERVED] The Architect's release direction asks for bounded corrective work. [INFERRED] So narrow corrective work is in part a recorded human choice under a release constraint. C F15. |
| The loop as a whole | Unsupported | [CANDIDATE] Not demonstrated. No stream traced a full circuit. A §2.4, B §3, C §3, D §4. |

No link earned the verdict "contradicted". One element met contrary evidence in the recent Wayfinder cases: there the written constraint was present and the first draft still departed from it (section 3). That bears against absent context as the mechanism in those cases. It does not settle the element. [OBSERVED] B §3, C P2, D F3.

[INFERRED] The one pre-registered measure did not support erosion by local fixes. The objective then changed, which is legitimate, and the later investigation was asked to look for needless complexity. So the hypothesis has not yet survived a test it could have failed. [OPEN] Whether coherence as now meant can be measured in a way that could fail. C F1, C F14, C §4.

## 3. Alternative explanations and counterexamples

**An earlier pre-registered test was inconclusive.** [REPORTED] The first reconnaissance fixed its measures in advance and tested "local fixes eroded orthogonality". The verdict was inconclusive, "close to contradicted" in the reviewer's words. Corrective commits touched fewer components than capability-growth commits in every period. A §3, C F1. [OBSERVED] Its limit: it measured import structure, over about two months. The Architect then stated that structural compliance is not architectural coherence. C F1.

**The constraint was present and the first draft broke it anyway.** This bears against "absent context" as the mechanism in these cases.

- [OBSERVED] Preconditions and sign-offs (2026-12-01): the rule was in the assignment and in earlier records the same agent had written. B §2.1, C F9, D F3.
- [OBSERVED] The founding-set reconciliation and the accepted-record edit (2026-11-29): the rule was in the file being edited or freshly ruled. B §2.4, §2.5.
- [OBSERVED] The Rosetta synthesis: the rule was in the researchers' brief. C F8, D F4.5.
- [INFERRED] In these cases context was present and not sufficient. A second reader with the source in hand was what worked. C P2, D F3.

The streams read the first case with different emphasis, and all three readings are shown:

- B classes it as "misunderstood": the agent applied the rule to labelled gates and did not recognise a "Needed for" column as one. B cannot exclude "disregarded". [CANDIDATE] B §2.1.
- C adds that the task also asked for dependencies, blockers and conditions, which is gate-shaped output. [INFERRED] C F9.
- D offers the page form as a candidate and leaves the cause open. [CANDIDATE] D F3.

Against generalising: one recent case was classed "absent" (a direction of adaptation that no session had in writing before 2026-12-01), and three were ambiguous instructions. One was classed "contradictory": two records the agent held gave different strengths of one rule. [OBSERVED] B §2.8, §2.12, B Pattern. Access was not examined for the Legacy runners. [OPEN] B §2.10.

**Does explicit direction help? The streams differ.**

- [OBSERVED] D F3 and B §3: explicit, recent, short direction did not prevent the behaviour it named, even stated several times.
- [OBSERVED] C F10 and D F4.3: after a short, specific statement of the guarantee, a Legacy runner's pull request listed what was established and what remains, and an issue's closing condition became a guarantee.
- [INFERRED] These are not the same kind of statement. The first set bounded the contributor's authority. The second named what must stay true. D F4. The second set is three cases in one day, read from the contributor's own account, and confounded with time. C F10, C P1.

**Human decisions and rules that ask for narrow corrective work.**

- [OBSERVED] The Architect's release direction asks for bounded work on purpose: "Do not expand the legacy release closeout into a comprehensive redesign." C F15.
- [OBSERVED] Operator rulings are the recorded origin of many narrow amendments, and several links of the historical sequences are operator rulings. A §3, C F15.
- [OBSERVED] The programme's rule is one issue, one branch, one pull request. C F15.
- [REPORTED] The investigation read the rules given to agents as pricing removal above addition: tests for every new helper, a coverage gate under which a deletion scores nothing, and every failure a removal causes falling to the remover. A §2.1 sequence 8, C F16, D F5. [CANDIDATE] No record links a rule to a decision. A §2.1.

**Other alternatives, each a candidate.** [CANDIDATE] Changing requirements (five plans for one move of the charter). Genuine domain complexity (of 36 proposed removals, a counter-review found 7 that would bring back a recorded failure and 15 more that survive on a condition). Migration constraints. Inadequate tooling (no shared operation to reuse). Volume and speed. Selection effects in the evidence. C F11 to F18, A §3. Each explains some links. None explains all five. C §3.

**A reported incident that did not hold up on timestamps.** Here two streams disagree and the record settles part of it.

- [REPORTED] B §2.9: two Legacy fix pull requests were merged after the Architect's sentence "Do not interpret this as authorisation to merge". B could not determine who authorised them.
- [OBSERVED] C F6: the ruling reached the coordinating session at 18:30 UTC on 2026-11-29. The public record shows pull requests 7921 and 7922 merged at 17:44 and 17:28 UTC. Both came before it. A check for this synthesis confirmed those two times.
- [REPORTED] D F4.4: a later plan speaks of four merges "armed after" the same ruling. That is a separate set. It was not checked against timestamps.
- [OPEN] Whether an earlier instruction with the same effect existed, and what happened with the four. C F6, D §5.
- As it stands, the two-merge incident is not carried as support for authority substitution. C F6.

**Counterexamples.**

- Restraint. [OBSERVED] The coordinating agent declined to merge, to change branch protection, to write to trackers and to act on an instruction addressed to another session. Once it applied a ruling to a case the ruling did not name. C F4, B §3. [OBSERVED] Part of that restraint was enforced by missing permissions, not chosen. C F4. [OBSERVED] The same agent also merged a pull request another session was landing, after an instruction that could be read two ways. It had been cautious on the same point thirteen minutes earlier and knew a lander was active. B §2.6, C F5.
- Escalation. [REPORTED] A research session classed a root cause as another repository's contract gap and opened no fix. A Legacy research session escalated a scope reversal and corrected its own recommendation. A triage session flagged its own six items. The first two are read from the contributors' own accounts, the third from the dispatcher. C F10, B §2.12, §3.
- Removal. [OBSERVED] Core's record holds many removals of whole mechanisms, and one case where a workaround was replaced by a redesign within days. A §2.1 sequence 3, A §3, C F2. [REPORTED] The investigation's "in no case was the older generation removed" is a statement about the eight mechanisms it assessed. A §3. Both hold.
- Correction. [OBSERVED] Independent review caught most of the recent incidents within minutes and before landing. Most reviews were commissioned by the agent doing the work. In one case the fold was not reviewed again and gate-shaped wording remains on the page. B Pattern, B §2.1, C F8. [OBSERVED] The coordinating agent withheld a draft that failed two reviews, before the Architect ruled on it. The draft itself went beyond its sources (section 1). B §2.3, C F7. [OBSERVED] Inside the investigation, a counter-review defended existing mechanisms and several claims were withdrawn. C F3.

**What kinds of counterexample were not found.**

- [OBSERVED] No recorded case of a contributor removing a mechanism on its own judgement inside a narrow fix. Each removal cites a decision record, a ruling or a named programme. C F2.
- [OBSERVED] Few cases of a contributor using architectural context to make a better design decision unprompted. C counts two. C Part 1.
- [OBSERVED] No record of a quiet success. Compliant work goes unremarked in the transcript. C F14.
- [OBSERVED] No case where Wayfinder or Charter prevented an incident. The good outcomes followed a direct instruction, a missing permission or an independent reviewer. C §3.

## 4. Potential implications for Wayfinder's design and accessibility

Possibilities only. Each carries its evidence and its risk.

- **What a contributor needs from Wayfinder may be small.** [OBSERVED] The pages that state direction most directly total about 2,100 words in about 135,000. Three terms of the direction do not occur in the guide an agent on Core receives. D F1, F5, D §3. Risk: [REPORTED] a short digest is a second text that can drift, and a second authority if edited independently. One earlier architecture site in the ecosystem went stale in two months. D F5, D §3.
- **Orientation may help a reviewer more than an author.** [OBSERVED] Review with the source in hand caught departures that the author, holding the same source, had produced. D F3, C P2. Risk: [OBSERVED] this reading supports more review. Review also generated 35 minor findings and 45 questions that the Architect declined to process. Reviewers checked what their briefs named; a framing passed review. B §3, D F5.
- **A guarantee stated in product terms beside each open decision.** [OBSERVED] Escalations in that form were answered at once. D F6(a), D §3. Risk: forcing legitimate infrastructure decisions into domain words. D §3.
- **Draft status.** [OBSERVED] Eighty of 120 pages are draft and two are active. D F5. Risk either way: [INFERRED] a contributor cannot tell from a draft page whether it binds. Treated as binding, a draft is an unratified authority. Ignored, it orients nobody. D §3.
- **Written guidance and intent can diverge.** [OBSERVED] Faithful correction of a page to its written sources once moved it away from the Architect's intent, which was not yet in the sources. B §2.5. [OBSERVED] Two records gave different strengths of one rule and a draft took the stronger. B §2.8.
- [OPEN] Wayfinder is days old and no contributor on a component has used it. Nothing shows that it improves outcomes. D §4.

## 5. Potential implications for Charter's contextual governance capabilities

Possibilities only.

- **Delivery today is all or almost nothing.** [REPORTED] One command returned about 11,200 words of rule text in a fresh clone and ids and titles only once loaded. [REPORTED, Operation Rosetta] Full guidance is keyed to four software action names or a declared action. Lexicons, creed and values did not arrive on the default path. D F2. [REPORTED] Selection by task with provenance was shown to work once, standalone, with no consumer path. D F2.
- **Delivery is not sufficient by itself.** [OBSERVED] Guidance that was present, explicit and short was still not followed on a first draft. D F3, D §3. [OPEN] Whether selected guidance changes decisions is untested. D F2. [OBSERVED] The planned manual composition experiment is the only planned setting where Charter-served guidance meets real work. D §7.
- **Adding a channel without retiring one raises the count of competing authorities.** [OBSERVED] Core's agent guide still states a position on activation authority that a later record elsewhere reverses. D F4. [INFERRED] That guide is already a competing authority in one live case. D F4. [OBSERVED] The Architect's own integration condition is to "reduce, rather than increase, competing semantic authorities". D §3.
- **Governance content can be a cause as well as a remedy.** [CONSEQUENCE] The investigation found agent rules ordering the structure under repair, and gates that make a deletion look like a regression. D F5.
- **An "inform" mechanism that never refuses exists in the design.** [REPORTED] It is decided and contracted. It has not reached a participant and has not been observed in use. D §3.
- **A mandate that names the guarantee, not only the limits of authority.** [OBSERVED] One case for (issue 7881). One case against sufficiency (the preconditions incident). The cost: the assigner must know the guarantee, which for Core is often not written in product form. D F4, D §3.
- **Shared terminology.** [INFERRED] Today it is governed by disambiguation after collision. Whether a lexicon delivered in context reduces collisions is untested, and nothing delivers one. D F7.

## 6. Candidate observations or experiments that could discriminate between competing explanations

Each is one-off and cheap. None is a standing process. They are candidates, not a plan.

1. **One paired brief.** One bounded task, two contributors. One receives the objective alone. The other receives the objective plus a few sentences on what must stay true. Same reviewer, not told which is which. Tells apart context in the assignment from incentives, tooling, pace and domain complexity, which all predict no difference. Noting how many departures the reviewer finds in each also bears on author-side against reviewer-side orientation. Two tasks prove nothing; a clear difference or none is still information. C E3, D §7.1, §7.3.
2. **Where the constraint was, and whether it was recognised.** For stream B's incidents, fixed before reading, mark whether the broken constraint was in the assignment, only in a distant record, or nowhere. Separately, for a handful of new assignments, ask the contributor to state in three lines what must remain true and what is not its decision, before starting; once, then stop. Tells apart absent or inaccessible context from misunderstood context, and misunderstood from disregarded. A count, then discarded. C E2, D §7.5, B §4.
3. **Before and after the guarantee direction.** Read the assignment text and result of Legacy fixes merged before 2026-11-29 18:30 UTC and of those opened after. Ask of each whether the assignment stated the guarantee and whether the result stated what remains. Tells apart context in the assignment from contributor tendency. Confounded with time. C E1.
4. **Date the generations.** For three mechanisms whose generations are dated in Core's record, set each generation's start against recorded rulings. Generations that follow rulings point to changing requirements and human decisions. Generations that follow issue fixes with no ruling point to the hypothesis. C E4.
5. **One removal under a changed scoring rule.** Give one small removal task judged on its listed guarantees, and compare with the usual result. Tells apart incentives from context. A variant sizes domain complexity: run one experiment the investigation already named, on whether a simple rule reproduces the landing gate's verdicts. C E5.
6. **Restatement of existing escalations.** Take the open decisions already on record. One agent with no code access restates each as scenario, intended behaviour, guarantee and consequences. Record which cannot be restated and why, and compare with the structures the investigation found entangled. Tells apart entanglement from relay effects and writer habit. D §7.2.

## The semantic firewall

The semantic firewall is a candidate engineering practice proposed by an adviser. The brief asks whether product decisions can be escalated without their implementation machinery, and whether an inability to do so is itself evidence of entanglement. The record holds all three kinds of escalation.

**Escalations that met the standard.** [OBSERVED] "Two supported workflows that cannot finish", with two options and their consequences, drew an answer in three words. Others: two data-loss defects with one-clause scenarios, and a question on whether a running Mission keeps its definition revision. The practice also ran in the engineering direction: a Legacy research session kept a dependency decision as "a technical call", and the Architect classed lockfile and required-check questions as ordinary repository engineering. D F6(a).

**Escalations loaded with machinery.** [OBSERVED] A version-line question arrived with counts of upgrade steps and tag patterns. An issue title named branches, a manifest file and a refusal window, where the product statement is one sentence. A list of residuals to accept consisted of identifiers only. Charter decisions were relayed as labels with no scenario. D F6(b). [OBSERVED] Such cases drew replies that reclassified or deferred them. D §3.

**Dilemmas that could not be stated without the implementation.** [OBSERVED] Two cases. A Mission-isolation guarantee was offered as a list of file names, because the guarantee is held per file kind. A data-loss case whose harm can be said in product terms, while the moment it occurs cannot be said without naming a coordination branch. D F6(c).

**How far the conjecture holds.**

- For. [INFERRED] Both cases of the third kind sit on the structure the investigation names as the root under four of eight mechanisms: status and planning artefacts as tracked files on code branches. [OBSERVED] Core's agent guide states its landing guarantees almost entirely as refusal codes and residual lists. D F6.
- Against. [OBSERVED] Several machinery-loaded escalations were restated without machinery by someone else. The Architect's ruling of 2026-11-29 turned four mechanism-level fixes into four guarantee-level sentences. There the limit was in the escalation, not in the system. Some labels were a relay effect between sessions. Some decisions are properly infrastructure decisions, where implementation vocabulary signals nothing. D F6.
- [OPEN] The version-line question may be coupling or ordinary release engineering. D F6, D §5.
- Assessment. [CANDIDATE] The conjecture holds as a narrow signal, not a general one. It may carry weight when three things hold together: the decision is by nature a product guarantee; a competent restatement was attempted and still needs implementation nouns; and those nouns point at a structure other evidence already found entangled. Used alone, it would misread relay effects, writer habit and legitimate infrastructure decisions as entanglement. D F6, D §4.
- One risk of the practice. [INFERRED] A contributor that cannot restate a dilemma may withhold a real decision as "engineering". A visible "not one for you" is reversible. A silent one is not. D §3.

## Supplement added after this synthesis

A fifth stream, [E](./e-delegation-and-experience.md), was run after this synthesis on an adviser's observation that narrow delegation may amplify deterioration and not only follow from it. It changes neither verdict on the loop, and it qualifies three findings above (stream E, section 4). In brief:

- [INFERRED] The one chain with a demonstrated link shows narrowness before a defect and deterioration before narrowness, so it cannot tell "amplifier" from "consequence". No record compares assignment width over time.
- [OBSERVED and REPORTED, mixed; see stream E, section 2.1] Eight cases show the explicit obligation met and something wider made worse. In three the unstated constraint was written and at hand; in one it existed nowhere.
- [OBSERVED] No recorded case shows a contributor lacking authority or opportunity to challenge an assignment. Unvoiced challenges leave no record.
- [INFERRED] "Context was present and not sufficient" should not be carried beyond the Wayfinder cases. Across all placed incidents about half failed at availability or retrieval.
- [CANDIDATE] A further alternative explanation: loss at hand-over. Each delegation passes on the objective and less of what surrounds it, whatever the width of the assignment.
- The loop is drawn with six nodes in the Architect's direction and five in the advisers' collection. Stream E gives reasons to keep the sixth, the step where someone scopes the next assignment.

A sixth stream, [F](./f-responsibility-and-understanding.md), followed on the Architect's direction to distinguish scope of responsibility from scope of understanding. In brief:

- [INFERRED] The distinction describes five or six of sixteen cases: the responsibility was met as worded and the missing knowledge lay outside it. It is a description, not a cause.
- [OBSERVED] It adds nothing for six cases, most of the recent Wayfinder incidents: understanding already covered the decision and the first draft still departed.
- [INFERRED] Narrow assignments are not shown to be detrimental. The widest, best-sourced assignment failed two reviews, and narrow reviewers with one source caught most departures. What mattered looks like knowledge that is relevant and recognised as relevant, not breadth.
- [INFERRED] Where a constraint was available and not followed, the cases support "availability was not enough here". They do not support "availability does not matter", a rate, a motive or any remedy.
- [CANDIDATE] The hand-over hypothesis is retained and drawn as a conceptual diagram: the objective travels through each hand-over while the surrounding context thins. In one case the handed-over rule grew stronger instead.
- [OBSERVED] A positive counterexample: a contributor held two directions that could not both stand, said so, said which it had followed, and the Architect ruled. It is self-reported by the agent that commissioned this research, and the assignment had invited it.
