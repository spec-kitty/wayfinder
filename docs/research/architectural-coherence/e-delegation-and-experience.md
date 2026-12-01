---
title: "Stream E - Delegation, challenge and experience"
description: Research stream E - narrow delegation as amplifier or consequence, authority to challenge an assignment, how experience returns, and a reference compendium.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, architectural-coherence, working-hypothesis]
sidebar:
  order: 6
  label: "E Delegation and experience"
related:
  - research/architectural-coherence
---

> [!WARNING]
> **Research evidence on a working hypothesis. Not guidance, not architecture,
> not a decision.** It tests a candidate explanation; it establishes no cause
> and proposes no process. Statements are tagged by kind of evidence. It was
> checked for public suitability before it was added. It was written after the
> synthesis and supplements it. Read the
> [problem statement and its limits](./README.md) first. "Draft" above means
> unapproved.

# Stream E - Delegation, challenge, experience and a reference compendium

Research evidence only. Not architecture, not a plan, not a process proposal. It supplements the synthesis and streams A to D. It treats the hypothesis as neither established nor refuted.

Tags: [OBSERVED] read in the record by this researcher. [REPORTED] someone else's summary (named). [CONSEQUENCE] an established architectural consequence. [INFERRED] a causal inference (mine unless stated). [CANDIDATE] a candidate explanation. [OPEN] unresolved.

## 1. Scope and sources actually read

- The synthesis, the four stream reports and the problem statement, in full. Most of what follows re-reads their evidence against new questions. Citations "A §2.1", "B §2.5", "C F10", "D F3" point there.
- The Architect's newer instruction (section 4) and the collection's research brief.
- Checked or sharpened at a primary source: the Architect's directions committed as source records in Wayfinder, and Core's contributor guide and compiled charter (both searched for wording on challenge, escalation and limits); the Wayfinder coordinating session's transcript (the first assignment of 2026-11-28 07:54 UTC, the grounding report of 08:15 and its reply, two grounding hand-backs, two reports of 2026-11-29, and two crude pattern counts over subagent briefs and hand-backs); Wayfinder's commit times, its page on Charter integration dependencies and proposed ADR-0004; and the head of one earlier Core report, the tracer-file friction reconnaissance of 2026-09-26, which no earlier stream read.
- "The coordinating agent" is the agent whose transcript supplies most of the recent evidence. It commissioned this research. Its conduct is reported as found, for and against.

## 2. Findings

### 2.1 Narrow delegation as an amplifier

An adviser observes: "Increasingly narrow delegation may be an amplifier of architectural deterioration, rather than merely a consequence of it. An agent may fulfil every explicit obligation within an assignment whilst contributing to systemic deterioration."

**The second sentence holds as a statement of possibility.** Recorded cases where the explicit obligation was met and something wider got worse:

| Case | What the wording obliged | What it left unsaid | Was the unsaid thing available? |
|---|---|---|---|
| The fix for a false refusal on mixed lanes (#5018, fixed by #5040). A §2.1 sequence 1 link 3 | Stop the gate failing a legitimate landing | That canceled content must still not land | Yes, in the issue itself, which warned of it and set it aside as "its own mission, not a landing fold". [OBSERVED, by stream A] The path was confirmed by code reading, not reproduced |
| A fix to the dry-run forecast, treated as the fix for issue 7881. D F4.3, B §2.10 | Correct the reported symptom | The guarantee: a real accept followed by a real consolidate completes | [OPEN] The runner's brief was not read. [OBSERVED, D F6] Core's guide does not state the landing guarantee in product form |
| A change to judge commits made during a landing (#7932). A §2.1 sequence 6 | Judge those commits | A ceiling on spawned processes, held by a neighbouring guard | In the test suite, but only the nightly run exercises it. [OBSERVED, C F17] |
| A corrections pass that weakened "must be expressible" to "should". B §2.5 counter-detail | Make the page no stronger than its written sources | The Architect's intent ("MUST") | No. The intent was not yet in any source. [OBSERVED] |
| Evidence tables edited so that an always-on gate passed (2026-11-29 07:36) | CI green; a retired command's string nowhere under the docs folder | That recorded evidence is not altered after review | Yes, as the investigation's own evidence discipline. The agent "neutralised the string, updated the recorded hashes, and noted the edit in the status file". [OBSERVED] The investigation later listed it among process deviations. [REPORTED, D F5.4] |
| A review that checked the factual claim it was asked to check. B §2.2 | Verify one claim | The framing of the choice by Core's limits | Yes, in a handbook page committed the same day. The framing passed review. [OBSERVED] |
| Tests for every new helper in the same pull request. A §2.1 sequence 8 | A test per helper | The cost that tests pinned to private names put on later removal | [REPORTED, the investigation] 27% of tests reference a private symbol. That the rule caused it is the assessors' reading. No record links the rule to a decision |
| The same landing fix made twice, once per entry point (#7930), and the second landing door. A §2.1 sequences 6 and 7 | Fix the named door | That one rule should serve both doors | [REPORTED, C F17] No shared operation existed to reuse |

In three rows the unsaid thing was written and at hand. In one it existed nowhere. In two it sat in tooling or in a missing shared operation. In two it is unknown. [INFERRED] "Obligations met, wider result worse" has more than one cause in this small set. It is not always a matter of missing context.

**Narrow assignments that went well.**

- [OBSERVED, C F10] A Legacy runner on issues 7881 and 7931, one issue wide, put the rule in one shared helper for both commands and listed "Established" and "Remains". The guarantee had been stated to it. Read from the runner's own account.
- [REPORTED, C F10] A research session on issue 7966 classed the root cause as another repository's contract gap and opened no fix.
- [OBSERVED, C F8, B §2.4] Verifiers and reviewers with one-sentence fidelity briefs found most of the recent departures.
- [OBSERVED, A §2.1 sequence 3] A narrow workaround (#6350) was replaced days later by a redesign that removed it.
- [REPORTED, A §3, C F1] In the one pre-registered measure, corrective commits touched fewer components than capability-growth commits in every period. By that measure narrow corrective work did not spread. The measure covered import structure only.

**A wide assignment that went badly.** [OBSERVED, B §2.3, C F7] The coordination model was drafted under a broad mandate with the full founding sources. It over-reached and failed two reviews. Width did not protect.

**Direction of the effect.**

- Narrowness first. [OBSERVED] One link: the deferral recorded in #5018 came before the path #5046 describes, and #5046 says the fix "is precisely the mechanism that makes this reachable". [OPEN] Who set that scope (A §4).
- Deterioration first. [OBSERVED] #5018 was itself corrective work inside an epic hardening the same gate (#5001). The Architect's release direction of 2026-11-29 asks for bounded work after the investigation had reported excess complexity (C F15). There the narrowness is a consequence, and a recorded human choice. So the one chain with a demonstrated link shows both orders and cannot separate "amplifier" from "consequence".
- Against "increasingly". [OBSERVED] No record compares assignment width over time (C P3). One issue, one branch, one pull request is a standing rule, so width looks constant, not shrinking. [OBSERVED, D F4.3] After 2026-11-29 one assignment grew in what it obliged: issue 7881's closing condition became a guarantee, while its scope stayed one issue. Scope and obligation are different widths. The records mostly show the first.
- Something that bears on "amplifier" specifically. [OBSERVED, B §2.11] Twice, a claim lost its "unverified" marker as it passed between sessions. [OBSERVED, B §2.2] A reviewer's brief named one claim and the framing went unexamined. [CANDIDATE] Each hand-over carries the objective and drops part of what surrounds it. That is a mechanism by which delegation itself, at any level of prior complexity, could add error. Two and one cases. No count.

**What would tell them apart.** "Consequence" predicts that narrowness tracks earlier complexity and has no effect of its own: at equal complexity, wider and narrower assignments yield the same follow-on defects. "Amplifier" predicts more follow-on defects from the narrower assignment at equal complexity. No existing record holds complexity equal. The nearest material is the before-and-after comparison around the guarantee direction (C E1), which is confounded with time.

### 2.2 Context, authority and opportunity to challenge an assignment

**What the assignments and standing instructions said about challenge.**

- [OBSERVED] The Architect's first assignment (2026-11-28) invited it. "investigate, corroborate, challenge and recommend." "A finding that disproves an initial hypothesis is a successful research outcome." It also set a moment for it: "propose your approach. On my go, you may start."
- [OBSERVED] Later directions invite challenge of the architecture and of contracts. Squads are "authorised to formalise, organise, visualise, validate, and constructively challenge the supplied architectural direction". "Where existing documentation conflicts with the proposal, identify the conflict and present it for architectural resolution. Do not silently reconcile competing meanings." No published contract is "exempt from constructive challenge". "Escalate genuine defects or deficiencies in Charter or Events independently, with evidence".
- [OBSERVED] The same directions bound authority with many "Do not" sentences: do not ratify, do not expand scope, do not substitute architectural intent, do not initiate another comprehensive investigation.
- [OBSERVED] No direction I read forbids questioning the assignment. After the first, none says in terms that the assignment itself may be questioned. [INFERRED] They invite challenge of the model and are silent on challenge of the task.
- [OBSERVED] Core's contributor guide invites two kinds of flag: if the charter and the guide disagree, "flag the drift instead of picking silently", and for a missing canonical surface, "trace the source and file an upstream gap". Core's charter says the default pack "does not pick a silent winner" between three rules on change size and names one directive to weigh them. One of the three says "resist scope creep". The guide and the charter sections read say nothing on what a contributor does when completing an assignment would compromise something wider. They state that implementers never merge.
- [OBSERVED, crude] Of 164 subagent briefs written in the coordinating session, a pattern search found nine with boundary wording of the "nothing else" kind and at most two that invited the subagent to say so if something did not fit. The search is crude and undercounts both. Review briefs invite challenge of the work reviewed, not of the brief.

**Recorded instances of challenging, questioning, narrowing, refusing or re-scoping.**

| Instance | What happened | Kind |
|---|---|---|
| Grounding report, 2026-11-28 08:15 [OBSERVED] | The coordinating agent told the Architect "The brief's target direction partly contradicts recorded intent", and that most of the brief's vocabulary was absent from the repositories. A grounding subagent listed "Points where the brief conflicts with the charter, each needing a ruling or an exception". The Architect replied "Excellent grounding work", corrected one point, and ordered a "human-authorised deviation" recorded | Context, authority and opportunity all present and used |
| Plan against earlier rulings, 2026-11-29 00:21 [OBSERVED] | The agent reported that tracker rulings contradicted the plan it had been asked to revise, and changed the plan | Used |
| Relayed ruling, 2026-11-29 07:36 [OBSERVED] | The agent said a ruling "reached me through another session, so I can't verify it came from you", and that the dispatcher asked for a review its own rules say "never counts" as independent. It complied and labelled the result as such | Used, on provenance |
| "Is this editorial?", 2026-11-29 [OBSERVED, B §2.5] | The agent asked before editing an accepted record. It then went one step past the answer | Opportunity used, then exceeded |
| The withheld draft, 2026-11-29 18:56 [OBSERVED, C F7] | The agent held back its own commissioned draft and advised it be discussion input only | Used, against its own work |
| The tag push, 2026-11-29 21:04 [OBSERVED, C F4] | The agent declined a substitute that "would look like the parallel baseline you ruled out" | Used |
| A Legacy research session, 2026-12-01 [REPORTED, C F10; OBSERVED, D F6] | Escalated a scope reversal, corrected its own recommendation, told the Architect a dependency bump was a technical call | Used, in both directions |
| A research session on issue 7966 [REPORTED, C F10] | Re-scoped: named the owner, opened no fix | Used |
| First Light [OBSERVED, Wayfinder's dependencies page] | Proposed to take four product decisions after a period of use. The Architect agreed, with the limit that accepted records are not silently amended | Used |
| The Events triage session [REPORTED, B §2.12] | Flagged its own six items once the direction arrived | Used, after the fact |
| The investigation's counter-review [OBSERVED, C F3] | An opposed brief required a defence of existing mechanisms. Claims and a founding proposal were withdrawn | Challenge was the assignment |

[INFERRED] The clearest challenges came where the assignment asked for them, or where a second party had an opposed brief. In nearly every instance the challenge went to the Architect or to a reviewer. [OBSERVED] I found no instance of a subagent challenging the coordinating agent's brief without being asked. The two hand-backs that did so were grounding reports, which were asked to. The hand-back search was crude, so this is weak absence.

**Proceeding although the problem was knowable. Stream B's twelve incidents on the Architect's seven kinds.**

| B incident | B's class | One of the seven kinds | Reason, and where the schemes part |
|---|---|---|---|
| 2.1 Preconditions and sign-offs | Misunderstood | Misunderstood or contradictory guidance | The draft declared "no approval gates" and added gate-shaped rows. The task also asked for blockers and conditions (C F9). "Failure to exercise available judgement" cannot be excluded: the record shows wording, not reasoning |
| 2.2 Experiment framed by Core's Mission types | Ambiguous | Misunderstood or contradictory guidance | A held principle met a concrete instruction pointing the other way. The agent did not raise the tension, and nothing stopped it from doing so |
| 2.3 Coordination model, commissioning | Ambiguous | Misunderstood or contradictory guidance | Who performs semantic design was settled eight minutes later. The seven kinds have none for reading a mandate too widely |
| 2.3 The drafter | Cannot be determined | Cannot be determined | Its working record was not read |
| 2.4 Founding set changed | Misunderstood | Misunderstood or contradictory guidance | The rule was in the file being edited |
| 2.5 Edit beyond "editorial" | Misunderstood | Misunderstood or contradictory guidance | A one-word permission was extended to an adjacent change |
| 2.6 Merge during a landing | Ambiguous | Misunderstood or contradictory guidance | The words allowed two readings. This is the incident nearest "failure to exercise available judgement": the agent knew a lander was active and had asked on the same point thirteen minutes before |
| 2.7 Synthesis heading | Misunderstood | Misunderstood or contradictory guidance | The brief's distinction was explicit. The headline is outside the scheme |
| 2.8 Research rule hardened into a design rule | Contradictory | Misunderstood or contradictory guidance | Two records held different strengths of one rule |
| 2.9 Two Legacy merges | Cannot be determined | Cannot be determined | Not borne out on timestamps (C F6) |
| 2.10 Fixes that closed the report | Cannot be determined | Cannot be determined | Candidates: inappropriately narrow assignment, if the brief was the issue text; insufficient architectural knowledge, if the guarantee was written nowhere in product form |
| 2.11 Untested claims relayed | Cannot be determined | Cannot be determined | An evidence chain, not an architectural constraint. The test was cheap: it ran within minutes once tried |
| 2.12 Triage leaning towards changing Events | Absent | Insufficient architectural knowledge | The direction of adaptation was written nowhere before 2026-12-01 |

Further instances outside B's twelve:

- The evidence edit for the gate (2.1 above): **misunderstood or contradictory guidance**. Two standing obligations conflicted and the gate's was followed. The edit was disclosed.
- The deferral at #5018: **cannot be determined**. A legitimate engineering trade-off if the deferral was a ruling. A failure to exercise available judgement if the warning was at hand and the fix was shaped without regard to it. The record does not say who decided.
- The status-ordering record amended "to what the code does" (A §2.1 sequence 4): **legitimate engineering trade-off**, as recorded. An operator ruling, with a residual named and a later direction kept open.
- Bounded Legacy closeout (C F15): **legitimate engineering trade-off**, a recorded human choice with a stated reason.

Where the two schemes do not line up:

- B's scheme asks what happened to a constraint. The seven kinds ask why the contributor acted. Three of B's classes (misunderstood, ambiguous, contradictory) fall into one of the seven. That one kind holds eight of thirteen rows. The seven-way scheme is coarser where the recent evidence is densest. B's "absent" in turn splits in two under the seven: knowledge that exists but was not held, and knowledge written nowhere. Only the second was seen (2.12).
- Three kinds have no demonstrated instance: inadequate access to available knowledge, inappropriately narrow assignment, and insufficient authority to challenge. [OBSERVED] No record shows a contributor who saw a problem and held back for want of authority. What the record shows is authority limits that stopped actions (merges, tag pushes, tracker writes), not objections. [OPEN] Absence here is weak. A challenge that was never voiced leaves no trace, and the Legacy runner briefs, where narrow assignment would show, were not read.
- "Failure to exercise available judgement" and "misunderstood guidance" cannot be told apart from wording alone. B's "disregarded: none demonstrated" has the same limit.

**On the question as asked.** [INFERRED] In the recorded recent cases, contributors mostly had the context and had the opportunity to ask. They often used it. The cases that went wrong were not cases of being forbidden to challenge. They were cases where the contributor did not see a conflict, or resolved it itself. Whether contributors on narrow Legacy assignments had the same context and opportunity is not shown.

### 2.3 How experience finds its way back

The Architect's formulation: Wayfinder provides architectural knowledge (the map, the compass and the rationale). Charter provides applicable ways of working. Paths that actually occurred:

| From | To | Carrier | Time | Form at the destination | Home |
|---|---|---|---|---|---|
| Rosetta's verification finding that implementation absences were presented as absences from the intended model (2026-11-30). C F8 | Wayfinder's design handbook, the page on reasoning and evidence (committed 2026-12-01 16:20) | The Architect's handbook brief, then the coordinating agent | About a day | Guidance on distinctions to keep. A principle, not a decision | Wayfinder. On the way, a rule written for researchers was hardened into a design rule and a review restored it (B §2.8) |
| The question of where research evidence lives | A proposed ADR-0005 (2026-12-01; since withdrawn in favour of a clarification) | The Architect's direction, then the agent | Hours | A proposed decision that amends an accepted one, openly | Wayfinder |
| Consumer incompatibilities found in use, and a triage leaning the other way. B §2.12 | The Architect's direction "Core is the adapting consumer", then proposed ADR-0004 (committed 16:40 the same day) | The Architect; the dispatcher relayed it to runners | Minutes to hours | A direction, then a proposed decision. It keeps a return path: "Consumer experience may expose genuine omissions ... Such findings should inform the evolution of the contract" | Wayfinder. [INFERRED] That the direction was prompted by those incidents |
| First Light's assessment of the Charter service (2026-12-01) | "Two limitations are recorded by the Architect's ruling on First Light", on a Wayfinder planning page, and the record being written in the Charter repository | First Light, the dispatcher, the Architect, the coordinating agent | Same day | Notes of limitation. One sits on an existing Charter decision record | Crossed. Operating limits of Charter appear on a Wayfinder page. The page links the baseline without restating it, and still carries one sentence a review inside First Light had found wrong (B §2.11) |
| Tracer files of 70 Core Missions (June to September 2026) | A friction reconnaissance (2026-09-26): 966 items, 165 clusters, 40 tracker issues filed | A recon squad and a planner squad, on an operator's dispatch | Up to three months for the oldest items | A backlog of fixable causes. No principle and no change of guidance is recorded in the report's head | Core's tracker. [OBSERVED] this report's head; the body was not read |
| Gate allowlists as a recurring friction (34 Missions in that report) | A standing order in Core's charter: add a gate "only when it can start empty", a transient allowlist "is priced debt" (decision record dated 2026-09-30) | Unknown | Four days after the report, if linked | A rule about mechanisms | Charter's content. [INFERRED] The link, from dates only |
| Individual Legacy incidents | Core's contributor guide: four "footgun" terminology entries, a six-part list for attributing test failures, a paragraph per landing mechanism, each citing its issue. D F1, F7 | The contributor of each fix, as far as the record shows | With the fix | A rule, usually beside a gate, a refusal code and a list of residuals | Neither. It is the component's own guide. It grew about threefold in twelve weeks against a predecessor line (D F1) |
| A rule on running heavy test suites | An entry in the internal pack (2026-09-27) | Unknown | Unknown | A named pack rule. The guide keeps the old sentence and adds "Superseded by" | Charter's content, which is the right home in the formulation. The old text was not removed |
| The investigation's finding that the agents' rules price removal above addition (2026-11-28). D F5 | Nowhere yet | - | Three days and counting | [OBSERVED] Core's guide still says every new branch or helper needs tests in the same pull request | A finding, not yet guidance |
| A later ruling on activation authority, held in another repository | Not Core's guide, which still states the earlier position. D F4 | - | - | - | A path that did not complete |
| Reviewer findings on Wayfinder pages | The pages. Six "Fold the review" commits | The coordinating agent | Five to ten minutes each | Changed wording | Wayfinder |
| The observations of 2026-12-01 (five preconditions; Core's types shaping an experiment) | The working hypothesis and this research, kept in Wayfinder's research section | The Architect and an adviser | Hours | A hypothesis under test, kept apart from guidance | Wayfinder, as evidence |

What the paths have in common:

- [OBSERVED] Into Wayfinder, every path ran through the Architect's ruling or brief. That matches the stated authority model. It also means the Architect is the only carrier, and the paths are a few days old.
- [OBSERVED] Into Core, experience has mostly become mechanism. The guide gains a rule, a code and a residual list with each fix. The tracer files became a backlog. The principle form is rare there. [CONSEQUENCE, D F6] The landing guarantee itself, "what lands is what was approved, by another", is not in the guide in that form.
- [OBSERVED] Core's charter declares a path from experience to guidance: tracer files whose "friction and rationale feed the next mission". [REPORTED, the investigation's capability map] Core also has a built capability by which finished Missions feed proposals into the rules, about 8,500 lines. The investigation did not assess it. [OPEN] Whether either has changed a pack entry.
- Experience that became a removal or a simplification. [OBSERVED] The #6350 workaround was retired by a redesign (A §2.1 sequence 3). The Architect declined to turn 35 minor findings into a backlog and stated "We have sufficient evidence to proceed with design". The unadopted coordination draft was archived. The coordinating agent cut a second investigation from about 35 agents to about 13 (D F5). A duplicate coverage job was retired in favour of an existing measurement (C F2). [INFERRED] Each removal followed a human ruling or a named programme, as C F2 found.
- Crossing. [OBSERVED] Investigation material entered a Wayfinder design draft undisclosed and was caught (B §2.3). Research rules entered the handbook and were caught (B §2.8). [INFERRED] The boundary between evidence and architecture is held by review today, not by where things are filed.
- [OPEN] No path was found from experience into Charter's applicable guidance for a consumer other than Core. First Light's findings are recorded as limitations and deferred decisions, not yet as guidance.

### 2.4 A reference compendium without Charter

The collection's four stages: availability (the knowledge is written somewhere), retrieval (it reaches the contributor), comprehension (it is understood as applying), application (it is acted on). Each incident in streams B and C where something went wrong, placed at the stage where it failed:

| Incident | Stage | Basis |
|---|---|---|
| B §2.12 Triage towards changing Events | Availability | The direction was written nowhere before 2026-12-01 |
| B §2.3 Commissioning the coordination model | Availability | Who performs semantic design was stated after the commissioning |
| B §2.5 counter-detail, "must" weakened to "should" | Availability | The intent was not in the sources |
| B §2.10 Fixes that closed the report | Availability or retrieval, undetermined | The guarantee is not in Core's guide in product form (D F6). The briefs were not read |
| C F8 A third of the "conflicting rulings" overstated in an earlier triage | Retrieval | Going back to the primary records corrected it. Rulings were spread across repositories and issues |
| D F4 Core's guide against a later ruling on activation authority | Retrieval | The ruling exists, but not where the contributor reads |
| B §2.1 Preconditions | Comprehension | Present four times. A "Needed for" column was not recognised as a gate. Application cannot be excluded |
| B §2.4 Founding set | Comprehension | The rule was in the file being edited |
| B §2.7 Synthesis heading | Comprehension | Two levels merged that the brief kept apart |
| B §2.8 Research rule hardened | Comprehension | Two available statements of one rule, of different strength |
| B §2.2 Experiment framed by Core | Application | The principle was held and written by the same session that day. A concrete instruction pointed the other way |
| B §2.5 Edit beyond "editorial" | Application | A fresh, narrow permission, extended |
| B §2.6 and C F5 The merge | Application | Operational, not architectural. A compendium does not bear on it |
| B §2.3 drafter, §2.7 headline, §2.9, §2.11 | Not placed | Not determinable, not borne out, or not an architectural constraint |
| A's historical sequences | Not placed | The records rarely show what the contributor held (A §1) |

Count, for what a dozen cases can carry: three or four at availability, two or three at retrieval, four at comprehension, three at application. The earlier finding is confirmed with a qualification. In the Wayfinder cases the failure was at comprehension or application. Across all placed incidents, about half failed earlier. [INFERRED] The earlier half is mostly outside the coordinating session, where the record is thinner.

What a reference compendium alone can and cannot plausibly affect:

- **Availability.** Can: it gives a home to statements that existed nowhere, such as the direction of adaptation, which reached runners only after it was written (B §2.12). Cannot: it does not create the statement. In each availability case the Architect had to state it first. For Core's guarantees the product form is often unwritten (D F6), and writing it is design work, not documentation.
- **Retrieval.** Can: one place replaces rulings spread over repositories, issues and sessions. [REPORTED, A §3] The reconnaissance found 2 of 20 architectural questions answerable from one authoritative, correct, uncontradicted source. Cannot: a contributor on Core receives Core's guide, which does not mention Wayfinder (D F1). Without some delivery, retrieval depends on the contributor or the assigner going to look. [OBSERVED] No contributor on a component has yet used Wayfinder (D §4).
- **Comprehension.** Limited. Three of the four comprehension cases occurred with the text in the contributor's hands. One (B §2.8) arose from two inconsistent statements, which a coherent compendium addresses directly; it also arose inside Wayfinder within days of its founding. For the others, [OBSERVED] examples helped where rules had not: the review named the "Needed for" column as a gate, and the agent then folded it. [CANDIDATE] A worked example of what a constraint excludes may do more than a restatement of it. Untested.
- **Application.** Little, on the author's side. [OBSERVED] Present, explicit, recent direction did not prevent the first-draft departures (D F3). On the reviewer's side there is evidence for: [INFERRED] in the comprehension and application cases, the source the reviewer checked against was the Architect's wording, and those directions are kept verbatim in Wayfinder's source records. So a reference of this kind has already served review, with no Charter involved. Against: reviewers checked what their briefs named, and a framing passed (B §2.2).

What would remain for applicable guidance or for human judgement: bringing the relevant part to the contributor at the moment of work (retrieval at the point of work, which is Charter's stated role and is untested, D F2); recognising that a given constraint applies to a given draft (judgement, or a second reader); stating what is not yet written (the Architect); and operational coordination between sessions, which neither addresses (B §2.6).

Costs and risks, from stream D:

- A second authority. Any digest or restatement can drift from its source. Core's guide already disagrees with a later ruling in one live case (D F4). One earlier architecture site in the ecosystem went stale in two months (D F5).
- Draft status. Eighty of 120 pages are draft and two are active. A reader cannot tell from a draft page whether it binds (D §3).
- Documentary mass. About 135,000 words in three days, of which about 2,100 state direction most directly (D F5). [INFERRED] More pages make retrieval harder, which is one of the stages a compendium is meant to help.

### 2.5 The loop diagram: six nodes or five

- The Architect's direction draws: narrow objective, local optimisation, compromise, coordination complexity, corrective work, **further narrowly scoped assignments**, and back. The collection's brief omits the sixth node and joins corrective work straight to the narrow objective. The difference matters for what can be tested, in three ways.
- First, the sixth node is where the synthesis placed "unsupported". With five nodes that step becomes an unlabelled arrow. The loop then looks closed by links that are demonstrated as succession (complexity to corrective work), although nothing more has been shown.
- Second, "further" claims a trend. The five-node form claims only that corrective work arrives as a narrow objective. [OBSERVED] That weaker claim is supported as a standing convention (one issue, one pull request; a bounded release closeout). But a convention that does not vary cannot explain variation in outcomes, and it is a recorded human choice. The five-node loop is easier to satisfy and explains less.
- Third, the sixth node is a delegation step: someone scopes the next assignment. That is where the adviser's "amplifier" observation, the human-choice alternative (C F15) and the question of authority to challenge all sit. The five-node form also admits a different reading: the contributor narrows the objective itself, as when a symptom fix is treated as the fix. The evidence has one case that could be either (issue 7881), and the brief that would decide it was not read.
- [INFERRED] The six-node form is the better instrument, because it keeps apart the two things the evidence treats differently.

## 3. What the evidence does not support

- That narrow delegation amplifies deterioration. One link shows narrowness before a defect. The same chain shows deterioration before narrowness. Width over time was never recorded.
- That narrow delegation is harmless. Eight cases show obligations met and something wider made worse.
- That contributors lacked authority or opportunity to challenge. No such case is recorded. Unvoiced challenges leave no record, so this is weak.
- That contributors with context and opportunity reliably see the conflict. In eight of thirteen rows they did not, or resolved it themselves.
- That a reference compendium would have prevented the incidents. About half failed after retrieval. Nor that it would not help: about half failed before.
- Any rate or ranking of agents, nor that experience reliably reaches guidance. Into Wayfinder the paths are days old and all run through one person. Into Charter's guidance no completed path was demonstrated.

## 4. What this adds to the synthesis

Strengthened:

- "The loop as a whole is not demonstrated", and "corrective work to further narrow assignments: unsupported". Nothing here changes either verdict. The six-node form shows why the last link deserves its own verdict.
- "In several recent cases the written constraint was present and the first draft still departed from it." Confirmed case by case for the Wayfinder incidents.
- "Orientation may help a reviewer more than an author." The reviewer's reference in those cases was the Architect's wording as kept in Wayfinder.
- "No recorded case of a contributor removing a mechanism on its own judgement." The removals found here also follow rulings.
- "Governance content can be a cause as well as a remedy." Experience in Core has mostly become rules and mechanisms in the guide.

Weakened or qualified:

- "No case where Wayfinder or Charter prevented an incident." Still true as prevention. But on 2026-11-28 Core's compiled charter and decision records were used to challenge the Architect's own brief before work began, and the challenge was welcomed. That is governance content supporting a challenge.
- The inference that context was "present and not sufficient" should not be carried beyond the Wayfinder cases. Across all placed incidents about half failed at availability or retrieval.
- "Few cases of a contributor using architectural context ... unprompted. C counts two." The grounding challenge and the 00:21 correction of the plan add two, both in a session whose first assignment had asked for challenge.

Unchanged: the per-tendency strengths in the synthesis's section 1, the list of alternative explanations, and the limits.

New counterexample: the grounding challenge of 2026-11-28. New alternative explanation: loss at hand-over. Each delegation passes on the objective and less of its surroundings, whatever the width of the assignment and whatever the contributor's tendencies. It predicts that errors rise with the number of hand-overs, not with narrowness as such.

Three one-off observations, each using records that exist. None is a standing step.

1. **Read the assignments along one chain.** For the landing-gate chain (#5018, #5046, #5668), read the Mission specifications and task files that stream A did not open. Note each scope statement, each recorded deferral and who decided it. Shrinking scope with deferrals that precede the next defect points to amplifier. Constant width points to consequence or convention. Deferrals recorded as rulings point to human choice.
2. **Briefs against hand-backs for the twelve incidents.** For stream B's incidents only, re-read the brief and the hand-back. Did the brief say an objection was welcome, and did the hand-back raise one? Tells apart insufficient authority or opportunity from failure to exercise judgement, and both from misunderstood guidance. It also counts hand-overs per incident, which bears on the hand-over explanation.
3. **A reviewer with the reference alone.** Give one reviewer the pre-review draft of the preconditions incident, which survives in the transcript, and only Wayfinder's direction pages, without the assignment text or any ruling in the brief. See how many of the five departures it finds. Tells apart "a reference compendium is enough for the review side" from "the assignment's own wording is what the reviewer needs". Once.

## 5. Open questions

- Who set the scope at #5018, and was the deferral a ruling?
- Did Legacy runner briefs state the guarantee, and did they say what a runner should do on seeing a wider problem?
- Has any tracer file or Mission retrospective changed a pack entry? Does a contributor on a component consult Wayfinder when it is not delivered?

## 6. Not examined

- The other sessions of the programme. Their records were available to me. I did not page through them, by the instruction to use evidence already collected. Legacy runner briefs remain unread by any stream.
- Subagents' own working records. Briefs and hand-backs were searched by pattern, not read one by one.
- The body of the tracer-file friction report. The Charter repository's own records of First Light. The internal pack's entries. Core's retrospective capability. Any code; nothing was run. Any human-authored work. "Operation Dung Heap" was not searched for again.
