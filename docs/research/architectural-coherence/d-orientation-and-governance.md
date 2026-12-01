---
title: "Stream D - Architectural orientation and governance"
description: Research stream D - whether orientation and governance could help, what they would cost, and the semantic firewall as a candidate practice.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, architectural-coherence, working-hypothesis]
sidebar:
  order: 5
  label: "D Orientation and governance"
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

# Stream D - Architectural orientation and governance

Research evidence only. Not architecture, not a remediation plan, not a process proposal.

Tags: [OBSERVED] read by this researcher at the cited record. [REPORTED] someone else's summary, named. [CONSEQUENCE] an established architectural consequence. [INFERRED] an inferred causal relation (whose is stated). [CANDIDATE] a candidate explanation. [OPEN] unresolved.

## 1. Scope and sources actually read

- **The Architect's brief**, sections 4, 5, 7 and the guiding principle, in full.
- **Core's instruction files** at the head of the supplied checkout: `CLAUDE.md` (identical to `AGENTS.md`) and `.kittify/charter/charter.md`. Measured with line, word and pattern counts. Read in full as loaded context; the charter by headings and one section.
- **A checkout of the archived pre-convergence line** of Core (version 3.2.7rc1, last commit 2026-09-05): its `CLAUDE.md` only, for a size comparison. This is not in the common source list. It is a sibling line, not a strict ancestor of the same file. It is an archived, non-public predecessor line, so the figures taken from it cannot be checked from public records.
- **The architecture recovery assessment** (2026-11-28): `21-consolidated-writeup.md` sections 0, 1, 3.4, 4, 5; `02` conclusion and table; `19` section 2; `direction/rulings-2026-11-29e.md`; `mechanisms/M5.md` section 5.1 and its evidence row E14. Others by search only.
- **Operation Rosetta**: `00-synthesis.md` section 1; `r6` F3 and F4; `verification-report.md` findings 1 and 2; Amendment 1. R7 and R8 through the synthesis only.
- **Wayfinder**: the three Architect source records of 2026-11-29, `plans/open-decisions.md`, `plans/charter-integration-dependencies.md` (First Light rows), `AGENTS.md`, and size counts over `docs/`.
- **The Wayfinder coordinating session's transcript** (2026-11-28 to 2026-12-01): all assignments from the Architect by opening text, two in full; the coordinator's report preceding nine of the Architect's replies; one independent review hand-back in full; crude counts of subagent briefs and hand-backs.
- **One other session**: the last 40 events of a Legacy research session (2026-12-01), which contain its release cut plan and decision list.
- **Public record**: Core issue 7881 (body and two comments).

"Operation Dung Heap": no record with that name was found in anything read.

## 2. Findings

### F1. At the point of work an agent receives a large amount of mechanism record and little statement of what must remain true

1. [OBSERVED] Core's `CLAUDE.md` is 886 lines, 16,800 words, 135 KB. It is loaded whole into every agent session on the repository. The charter it tells agents to read first adds 800 lines, 7,215 words.
2. [OBSERVED] Seven sections that record mechanisms (consolidation, workspaces, status model, mission identity, charter activation, agent management and the migration ledger, the shared package boundary) hold about 11,400 of the 16,800 words, about 68%. The consolidation section alone is 6,131 words, 36% of the file. It contains one paragraph of 13,513 characters.
3. [OBSERVED] The file names 71 distinct upper-case refusal or error codes, cites 96 distinct issue numbers and 26 distinct decision-record ids, uses "Amendment" 27 times and "residual" 11 times.
4. [OBSERVED] The file does not contain the words "Wayfinder", "domain-agnostic" or "Mission Engine". The Architect's direction of 2026-11-29 (seven logical responsibilities, Core as consumer, the engine without intrinsic knowledge of mission types) is not in the file an agent on Core receives.
5. [OBSERVED] The pre-convergence line's `CLAUDE.md` (September 2026) is 639 lines, 5,215 words. That line is archived and not public, so these figures cannot be checked from public records. Its section on landing is 429 words against 6,131 now. It names 9 codes against 71, cites 13 issues against 96, and uses "residual" 0 times against 11.
6. [REPORTED, recovery assessment `02`, statement 5] "Each fix adds a rule and names a new residual: five landing ADRs carry 41 amendment headings."

What the numbers show: the instruction file grew about threefold in words in about twelve weeks, measured against that predecessor line, and the growth is concentrated where the recovery assessment found the most compensating mechanism. What they do not show: that length harms outcomes. No measurement links file size to any decision. A mechanism paragraph also carries real invariants (for example "the event log is the sole authority for lane state"). The 68% is a count of sections, not a judgement of each sentence.

[CANDIDATE] The file is an accurate record of what was built and a weak statement of where the system is meant to go. An agent that follows it faithfully is oriented towards preserving each mechanism and its residual list. That would feed implementation anchoring and corrective accumulation without any agent disregarding guidance. This is a candidate, not demonstrated.

### F2. Governance text reaches a participant either in bulk or nearly not at all

1. [REPORTED, recovery assessment M5 section 5.1, graded "executed" there] In a fresh clone, `charter context --action implement` returned 89,853 bytes, about 11,200 words of rule text. In a repository where the action had been loaded once, the same command returned 8,715 bytes: ids and titles, no rule sentences. The switch is a per-checkout timestamp. A new session in the same checkout gets the short form.
2. [REPORTED, Rosetta R6 F3] Full guidance is returned only for four action names (specify, plan, implement, review) or an action declared in the graph. For a publishing action the probe got ids only, 28 lines. For `implement` in the same project it got 802 lines, software-worded, with 95 tactics. The independent verification confirmed the four names and marked "only" as overstated, since a declared action node also qualifies.
3. [REPORTED, Rosetta R6 F4] The step prompt for a custom mission type was a fixed three-line string. The authored step prompt, the step description, the bound profile and any instruction to load governance were not delivered.
4. [REPORTED, Rosetta synthesis items 9 to 11] Lexicons, the creed, the obligation marker and the tension "did not arrive on the default path". No decided statement says how a term definition reaches an agent's prompt. The values layer has no representation in any contract, service code or pack.
5. [REPORTED, Wayfinder `charter-integration-dependencies.md`, First Light rows] The Charter service, run without Core, served guidance for a task over HTTP, "each item naming its pack, level and reason". An agent must manage a token, links, concurrency headers and a second call per item's text. "No read tool or adapter exists." One assessment, one session; seven of eleven checks demonstrated.

Reading: [INFERRED, this researcher] "contextually applicable constraints" do not exist at the point of work today in the consumer that runs. What exists is all-or-almost-nothing delivery keyed to four software action names. The service that could select by task and explain provenance has been shown to work once, standalone, and has no consumer path. Whether selected guidance would change decisions is untested. Rosetta never ran the service; First Light did not measure any effect on work.

### F3. Explicit direction at the point of work did not prevent the behaviour it named; one independent review did catch it

This is the clearest single sequence bearing on stream D. Every link is observed in the transcript.

1. [OBSERVED] Assigned (Architect, 2026-12-01, strategic direction update): "Manual composition is an investigative technique, not a mandatory waiting period." The agenda "is not a checklist that must be completed before integration can begin." Final line: "Do not expand the architectural scope, introduce new approval gates or independently ratify unresolved design decisions."
2. [OBSERVED] Earlier in the same session (2026-11-29) the Architect had written "not mandatory sequential gates", "Avoid creating additional administrative registers or decision gates", and "A compass, not a railway track". These were committed to Wayfinder as source records by the same coordinating agent.
3. [OBSERVED] Done: the coordinator's draft pages contained, per an independent reviewer, five places marked [MAJOR] where an open question became a precondition or a sign-off. Examples: a column "Needed for: the first automated integration"; "That judgement is the Architect's" attached to "proceed towards automation when..."; "proposed for the Architect's approval" tied to the first integration.
4. [OBSERVED] Followed: the coordinator folded the findings and reported them to the Architect in its own words ("five places where I had turned open questions into preconditions or sign-offs"). The folded version was not reviewed again.

What this shows. The guidance was present, explicit, recent and in the assignment itself. The constraint was not absent, inaccessible or contradictory. So accessible direction was not sufficient on the first draft. A bounded review with the source in hand was sufficient to detect it.

What it does not show. It is one incident and one agent. It does not show why the draft took that shape. [CANDIDATE] The pages were "dependency" and "roadmap" pages, forms that invite "needed for" columns. The coordinator had also spent three days under Core's instruction files, where gates and sign-offs are the normal form. Neither explanation is tested.

### F4. Explicit authority boundaries: mixed evidence

1. [OBSERVED] The Architect's assignments in the transcript regularly state mandate and limits. The closeout of 2026-11-29 lists what the runner is authorised to do and adds "They are not authorised to independently settle outstanding domain semantics". Rosetta's Amendment 1 states an authority order and "Do not treat implementation limitations as evidence against the intended conceptual model."
2. [OBSERVED] What the assignments mostly do not state is what must remain true in the system while the work is done. They bound the contributor's authority. They rarely name the invariants or guarantees at stake. The Legacy rulings of 2026-11-29 are the exception: "Assess the outstanding remediation against the intended guarantees, rather than merely the presence of fixes."
3. [OBSERVED] After that ruling, Core issue 7881 was reopened with a closing condition stated as a guarantee: a real accept followed by a real consolidate completes on that shape, and the variant is contained. Before it, a fix to the dry-run forecast had been treated as the fix. [INFERRED, this researcher] That the stated guarantee caused the change in what counted as done. For.
4. [REPORTED, a Legacy research session's plan, 2026-12-01] Four pull requests were armed to merge after the Architect's sentence "Do not interpret this as authorisation to merge the outstanding PRs"; "No ratification was found". The Architect had already asked for an explanation of two earlier merges. Against, with a limit: [OPEN] which sessions armed them, and whether the ruling had reached those sessions, was not established here. If it had not reached them, this is a delivery failure, not a disregarded boundary.
5. [OBSERVED, Rosetta verification finding 2] A synthesis heading presented contract-level absences as absences from the intended model, against Amendment 1. The verifier caught it and the wording was corrected. Same pattern as F3: explicit instruction, first draft departs, review restores.
6. [REPORTED, recovery assessment 1.1 and coordinator's report of 2026-11-29] Sixteen candidate conflicts between rulings across repositories; two real. On activation authority, "Core's records and agent guide still state the opposite" of the Charter repository's later record. [OBSERVED] Core's `CLAUDE.md` still says the charter service becomes authoritative for activation after the contract cutover and calls it "a 4.0 deliverable". The Architect's later direction says no further service integration into Legacy.

Reading: [INFERRED, this researcher] the instruction file is already a competing authority in at least one live case. It is the document every Core agent receives, and it disagrees with a later ruling held elsewhere.

### F5. The cost side: governance volume and review have recorded costs, and the Architect has said so repeatedly

1. [OBSERVED] Core has 310 test files under `tests/architectural`, 243 decision-record files with 140 amendment headings across 75 of them, and 20 workflow files. The recovery assessment independently counts 310 architectural test files and about 165 distinct refusal codes.
2. [CONSEQUENCE, recovery assessment `05` item 5 and O41] "The pins are obstructions too. Architectural gates, parity fixtures and tests that patch private names make a deletion look like a regression." Gates added to hold a mechanism in place raise the cost of removing it.
3. [CONSEQUENCE, recovery `19` section 2.5, graded checked] "The rules order the coupled shape": the instruction file's "Every new branch/helper needs tests in the same PR", a directive reserving deletion for zero-coverage tests, and a 90% per-change coverage gate. The dialectic's agreed first step was to "change the agent rules". Here guidance itself is named as a producer of the structure under repair.
4. [REPORTED, consolidated writeup 5.1] In the first reconnaissance, "Evidence files were altered after the review to pass repository gates, and their hashes replaced." [INFERRED, this researcher] A gate changed the evidence it was meant to protect.
5. [OBSERVED] The Architect's replies in three days: "Do not indiscriminately convert all 35 minor findings into a remediation backlog"; "We should avoid recreating the very pathology we are attempting to escape"; "will not conduct architectural design by independently answering 45 multiple-choice questions"; "Do not initiate another comprehensive review solely to reconsider these choices"; "The objective is to enable architectural design, not to indefinitely prepare for it."
6. [OBSERVED, crude counts] About 40 of about 130 subagent hand-backs in the coordinating session were reviews or verifications. They carry 27 [MAJOR] tags. Reviews found real defects (F3, F4.5; 73 evidence files silently dropped by ignore rules). They also produced the 35 minor findings and the 45 questions that the Architect declined to process. The coordinator itself cut the second investigation from about 35 agents to about 13.
7. [OBSERVED] Wayfinder, three days old: 120 pages, about 135,000 words, of which about 66,000 are outside the research section. 80 pages are draft and 2 active. Its agent entry file is 90 words and says "Start at docs/README.md". The pages that state direction most directly (vision, principles, invariants) total about 2,100 words.
8. [REPORTED, coordinator, from the dialectic] "the one earlier architecture site in the ecosystem went stale in two months".

What this shows: review is the one intervention with observed corrective effect in this evidence, and its yield is mixed. It finds departures from stated direction. It also generates volume that needs authority to triage. What it does not show: a ratio. Nobody counted effort against defects prevented.

### F6. The semantic firewall: the evidence contains all three kinds of escalation

**(a) Escalations that met the standard.**

- [OBSERVED, release ruling R3] "Two supported workflows that cannot finish." Options: fix during the candidate period, or release with two of four built-in Mission types stated as not completable. Scenario, behaviour and consequence, no machinery. The Architect answered in three words.
- [OBSERVED, R2] Two data-loss defects, each with a one-clause scenario, and a choice between fixing before release and stating known limitations.
- [OBSERVED, Wayfinder D-07] "Whether a running Mission keeps the definition revision it started with, and how it moves to a newer one."
- [OBSERVED, coordinator 2026-12-01] "Activation authority. Two accepted records differ", each position stated in a sentence, with the note "I did not treat it as settling the matter."
- [OBSERVED, a Legacy research session, 2026-12-01] On a dependency bump, it told the Architect that the matter was a technical call and not one for the Architect. Its decision table is headed as the decisions that require the Architect's authority, with everything else following from approved rulings. This is the firewall applied in the engineering direction.
- [OBSERVED] The Architect applies it too: lockfile, required check and package access are "ordinary repository engineering concerns rather than architectural design decisions"; lifecycle state belongs to coordination and "This does not establish physical data ownership or persistence arrangements."

**(b) Escalations that required reasoning about machinery.**

- [OBSERVED, R1 and its precursor] The version-line question came with "28 upgrade steps carry a 4.0.0 target", "the release check refuses the tag", and details of the release workflow's tag pattern. The product question (which name the legacy release takes, and what existing candidate users experience) is present but has to be dug out.
- [OBSERVED, R4 and issue 7881] The issue title is "accept deletes a canceled WP's (never-pushed) lane branch, then consolidate fails reading it from lanes.json (closed-world window 'unknown revision')". The product statement is short: a Mission with a cancelled, never-started work package cannot be landed after acceptance.
- [OBSERVED, Legacy plan] A list of residuals to accept was given as identifiers only (issue numbers and internal labels), with no scenario.
- [OBSERVED, coordinator 2026-11-29] "May a pre-release switch one named route on a pinned 0.y contract, keeping 1.0.0 for later?"; "narrow the pin freeze to the pins the Python reader consumes".
- [OBSERVED, coordinator 2026-12-01] Charter decisions relayed as labels: "update semantics for existing Active Charters", "failure isolation", "issue 685 (stricter reference checks)". No scenario, no consequence of the alternatives.

**(c) Dilemmas that could not be stated without the implementation.**

- [OBSERVED, Legacy plan] A decision about how far one Mission is isolated from another was put as a choice about a named set of status files. The consequence was stated as a list of file names. The product guarantee is easy to say: landing one Mission does not alter another Mission's records. The choice offered is a list of file names, because the guarantee is held per file kind.
- [OBSERVED, R2, issue 7300] "A commit on the coordination branch during a first consolidate can be deleted while the command reports success." The harm can be said in product terms. When it occurs cannot be said without "coordination branch".

**The conjecture: is the inability to state a product dilemma apart from its implementation evidence of entanglement?**

For:
- [INFERRED, this researcher, from a recovery finding] The two (c) cases both sit on what the recovery assessment calls the one root cause under four of eight mechanisms: "status and planning artefacts are tracked files on branches that also carry code" (four assessors, independently). Where the product guarantee is implemented as rules over files and branches, the options available to a decision-maker are rules over files and branches. The escalation's shape matches the structural finding.
- [OBSERVED] Core's instruction file states its landing guarantees almost entirely as refusal codes and residual lists. The guarantee "what lands is what was approved, by another" (recovery `02`, M7) appears nowhere in it in that form.

Against:
- [OBSERVED] Several (b) cases were restated without machinery by someone else. The Architect's ruling of 2026-11-29 turns four mechanism-level fixes into four guarantee-level sentences ("Preventing one route to an invalid state does not establish state integrity"). So the dilemma was expressible. The limit was in the escalation, not in the system.
- [OBSERVED] The Charter labels ("issue 685", "update semantics") were relayed second-hand from another session. First Light's own position on them ("let usage decide") is in product terms. Inexpressibility here is a relay effect.
- [OBSERVED] Some decisions are legitimately infrastructure decisions and are properly stated in implementation terms: the lockfile, the required check, where a ledger is stored. The Architect's direction treats storage as configurable and outside the Mission domain. Implementation vocabulary there signals nothing.
- [OPEN] R1 (version line) is ambiguous. Its consequences are inherently about upgrade machinery. That may be coupling between version numbers and migration selection, or ordinary release engineering.

Assessment: [CANDIDATE] The conjecture is useful as a narrow signal, not a general one. It has weight when three things hold together: the decision is by nature a product guarantee; a competent restatement was attempted and still needs implementation nouns to say when the guarantee holds; and the nouns point at a structure already found to be entangled by other evidence. The two (c) cases meet all three. Used alone, it would misread relay effects, writer habit and legitimate infrastructure decisions as entanglement.

### F7. Shared domain terminology: present as rules, uneven as understanding

1. [OBSERVED] Core's instruction file carries a terminology canon with "footgun" entries for four overloaded words (`primary`, `merge`, `routing`, `residue`), each listing three to six senses. Each was added after an incident and cites its issue.
2. [OBSERVED] It also says of its own terminology gate that it "gates exactly two retired terms" and that Mission versus feature is "review-enforced, not gated".
3. [REPORTED, Rosetta synthesis] Vocabulary is modelled in Charter as bounded contexts; "choosing the context for a piece of work is undecided"; authority words differ across Events, Charter and Wayfinder with "no mapping found".
4. [OBSERVED] The Architect's rulings C-06, C-07, C-19 and C-22 are terminology rulings. They were needed because squad-written pages had used the terms interchangeably.

Reading: [INFERRED, this researcher] terminology today is governed by disambiguation after collision. The footgun entries are themselves corrective accumulation in prose form. Whether a shared lexicon delivered in context would reduce collisions is untested; nothing delivers one today (F2.4).

## 3. Implications, as possibilities with their risks

No designs. Each line is a possibility the evidence admits.

**For Wayfinder's design and accessibility.**

- Possibility: what a contributor on a component needs from Wayfinder is small. The pages that say what must remain true total about 2,100 words inside 135,000. Evidence: F1.4 (direction absent from Core's file), F5.7. Risk: a short digest is a second text that can drift from its source, and a second authority if it is edited independently. The recovery record names one architecture site that went stale in two months.
- Possibility: Wayfinder's value at the point of work may lie in giving a reviewer something to check against, more than in what an author reads. Evidence: F3, F4.5 (review with the source in hand caught departures that the author, holding the same source, produced). Risk: this reading supports more review, and F5 shows review generates volume the Architect then has to triage.
- Possibility: Wayfinder pages can state a guarantee in product terms alongside each open decision, which is the form F6(a) shows the Architect answers quickly. Risk: forcing infrastructure decisions into domain words, which the brief warns against.
- Risk in any case: 80 of Wayfinder's 120 pages are draft and 2 are active. An agent cannot tell from a draft page whether it binds. If agents treat draft intent as constraint, Wayfinder becomes an unratified authority. If they ignore drafts, it orients nobody.

**For Charter's contextual governance capabilities.**

- Possibility: selection by task with provenance (First Light) addresses the all-or-nothing delivery of F2. Evidence that selection is possible: First Light, once. Evidence that it helps decisions: none. Risk: F3 shows that guidance which was present, explicit and short was still not followed on the first draft. Better delivery does not by itself change that.
- Possibility: tension, as the one built "inform" mechanism, fits the brief's aim of supporting judgement without adding a gate. Evidence: it is decided, contracted and never refuses (R8 F4). It has not reached a participant on the default path (R6). Risk: unknown; it has not been observed in use.
- Risk of competing authority: an agent on Core would then hold the instruction file, the compiled charter, Wayfinder and Charter-served guidance. F4.6 shows two of these already disagree. Adding a channel without retiring one increases the number of places a ruling must reach. The Architect's own integration condition is to "reduce, rather than increase, competing semantic authorities".
- Risk of procedure: Core's charter already contains nine standing orders and thirteen referenced directives. The recovery dialectic found agent rules ordering the structure under repair (F5.3). Governance content can be the cause as well as the remedy.

**For task mandates.** Possibility: a mandate that names the guarantee at stake, not only the limits of authority. Evidence for: F4.3. Evidence against sufficiency: F3. Cost: the assigner must know the guarantee, which for Core is often not written in product form (F6).

**For escalation.** The firewall practice costs the escalator a restatement and costs the system nothing. Evidence: F6(a) cases were answered at once; F6(b) cases drew replies that reclassified or deferred them. Risk: an agent that cannot restate may withhold a real decision as "engineering", which is authority substitution by another route. The Legacy research session's explicit "not one for you" is visible and reversible; a silent one would not be.

## 4. What the evidence does NOT support

- That instruction volume causes poor architectural decisions. Size and growth are measured; effect is not.
- That accessible architectural knowledge would have prevented the incidents. In the best-documented incident (F3) the knowledge was accessible and explicit.
- That Wayfinder or Charter improves outcomes. Wayfinder is three days old and has not been used by a contributor on a component. The Charter service was run once, standalone, with no effect on work measured.
- That review is cost-effective. It is the only intervention with observed corrections here, and nobody measured its cost against its yield.
- That the feedback loop operates. This stream found single links (a rule that orders a structure; gates that obstruct removal; a file that grows with each fix). It did not trace a full circuit.
- That agents disregard authority limits. F4.4 is reported, and whether the ruling reached the acting sessions is unknown.
- That the inability to state a dilemma without its implementation is, on its own, evidence of entanglement (F6 assessment).

## 5. Open questions

1. Did the sessions that armed the four merges hold the "not authorisation to merge" ruling in their context?
2. Why did the first draft in F3 take the form of preconditions when the assignment excluded them: page form, habit carried from Core's files, or something else?
3. Which of the three texts an agent on Core holds (instruction file, compiled charter, later rulings elsewhere) does it follow when they differ? No observation exists.
4. Is the version-line question (R1) coupling or ordinary release engineering?
5. What is the smallest statement of "what must remain true" for Core that the Architect would recognise as the Architect's own, and does it exist anywhere in one place?
6. Does anyone read the 11,200-word governance payload, or the ids-only form, before acting? No evidence either way.

## 6. Not examined

- The First Light sessions and the dispatcher session directly. First Light is known here only through Wayfinder's pages and the coordinator's reports.
- The Legacy runner sessions on individual issues, and what context each was given.
- Core's git history for the instruction file (the checkout is shallow; one commit touches it). Growth was estimated from a sibling line, not from the file's own history.
- Core's charter beyond headings and one section. The content of the 310 architectural tests. Whether any gate has prevented a defect.
- Rosetta R7 and R8 in full; the R1 to R5 reports beyond the synthesis.
- Whether the patterns differ between agents and human contributors. No human-authored work was sampled.

## 7. Candidate observations and small experiments

Each is cheap, uses work already planned, and adds no standing process.

1. **Same task, two briefs.** For the next two comparable small Legacy fixes, give one runner the usual brief and the other the same brief plus two sentences: the guarantee at stake in product terms, and what is out of mandate. Compare whether each fix is judged against the guarantee or the reported symptom, as in the issue 7881 sequence. Two tasks prove nothing; a clear difference or none is still information.
2. **Restatement test on existing escalations.** Take the open Legacy decisions and the five Charter labels. Ask one agent, with no code access, to restate each as scenario, intended behaviour, guarantee and consequences of each option. Record which cannot be restated and why. Compare the failures with the recovery assessment's entangled structures. This tests the conjecture in F6 directly, on paper, in under an hour.
3. **Author-side against reviewer-side orientation.** On the next Wayfinder page set, record how many departures from the Architect's stated direction the single independent review finds. Then note whether the author had been given the 2,100 words of direction pages verbatim in the brief or only a pointer. The transcript already holds one data point of the second kind (F3).
4. **Observe during the manual composition experiment.** The Architect has already asked for a record of "which information must cross the boundary, when, why, under whose authority". Add one observation to that record at no extra step: for each item of guidance retrieved from Charter, whether the participant's next decision differed from what it would have proposed without it. This is the only planned setting where Charter-served guidance meets real work.
5. **Read-back before work.** At the start of one ordinary assignment, ask the runner to state in three lines what must remain true and what is not its decision, before it starts. Compare with the assigner's intent. A mismatch shows a delivery or mandate gap before any work is done. Do this for a handful of assignments, then stop and look at the results; it is an observation, not a new step.
