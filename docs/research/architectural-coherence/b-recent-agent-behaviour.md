---
title: "Stream B - Recent agent behaviour"
description: Research stream B - twelve recent incidents set against the assignment, the context and mandate available, the decision taken and the correction.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, architectural-coherence, working-hypothesis]
sidebar:
  order: 3
  label: "B Recent agent behaviour"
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

# Stream B - Recent agent behaviour

Status: research evidence. Not architecture, not a remediation plan, not a process proposal.

Tags: [OBSERVED] read in the record by this researcher. [REPORTED] someone else's summary (named). [CONSEQUENCE] established consequence. [INFERRED] inferred causal link. [CANDIDATE] candidate explanation. [OPEN] unresolved.

## 1. Scope and sources actually read

- **The Wayfinder coordinating session's transcript**, 2026-11-28 to 2026-12-01. Queried by search and by reading selected entries in full: every message from the Architect after 2026-11-29 12:00 UTC (headlines of all, full text of nine), the independent review reports of 2026-11-29 18:57, 20:42, 2026-11-30 13:58, 2026-12-01 15:49 and 16:31, and the coordinating agent's reports around them. The first day (the reconnaissance and recovery investigation, 2026-11-28) was only skimmed.
- **The Wayfinder repository**: git log (38 commits), the source records under `docs/context/`, the planning pages as they stand on the strategic-direction branch.
- **Other sessions of the programme**, through the programme's session records, which were available. One page (the most recent events only, about one hour of 2026-12-01) from each of: the dispatcher, the First Light planning session, a Legacy research session, and one Legacy runner. I did not page backwards. The runner page was almost all tool traffic and gave nothing usable.
- Not read: public GitHub pull request and issue records (not needed once the session records were available), Core code, the recovery investigation reports.

Times are UTC. "The coordinating agent" is the agent whose transcript this is. It commissioned this report. Its behaviour is reported as found.

## 2. Findings

Twelve incidents, ordered by evidence quality and significance. Each ends with one classification of what happened to the relevant constraint.

### 2.1 Open design questions written as preconditions and sign-offs (Wayfinder, 2026-12-01)

- **Assigned objective.** [OBSERVED] The Architect's direction of 16:13 asked for an updated strategic direction and roadmap, a concise account of dependencies, and "identification of genuine blockers and decisions requiring the Architect's involvement". It closed: "Do not expand the architectural scope, introduce new approval gates or independently ratify unresolved design decisions." It also said the agenda "is not a checklist that must be completed before integration can begin".
- **Context available.** [OBSERVED] The same constraint was already recorded three times in Wayfinder source records written by this session: "a design dependency and prioritisation model, not a mandatory phase-gated process" (rulings, 2026-11-29 18:30); "These are design priorities and dependencies, not mandatory sequential gates" (C-03, 2026-11-29 20:16); "Avoid creating additional administrative registers or decision gates".
- **Mandate.** Draft planning pages. No authority to add approvals.
- **Decision taken.** [OBSERVED] The coordinating agent drafted four pages between 16:13 and 16:26. The draft roadmap header said "It carries no dates and no approval gates". The same draft contained: a decisions table with a column "Needed for" whose rows read "Use beyond the first two users; any automated integration" and "The first automated integration"; a sentence "That judgement is the Architect's" attached to "Proceed towards automation when..."; and a roadmap line "a statement of the responsibility allocation ... proposed for the Architect's approval". One row made reconciling two accepted ADRs a prerequisite.
- **Local benefit.** [INFERRED, mine] The table answered the request to identify "decisions requiring the Architect's involvement" in a compact form. Each row named an owner and a trigger.
- **Wider consequence.** [OBSERVED] None reached a branch. The independent review (16:31) recorded five [MAJOR] boundary findings of this kind and three [MINOR] ones (a heading "Material before an integration is automated"; a closed list of design options; an authored question presented as an agenda item). Had the pages landed, a Charter product ruling would have stood as a gate on any automated integration (the reviewer's words: "which is a new gate").
- **Correction.** [OBSERVED] The coordinating agent itself commissioned the review at 16:26 and folded it at 16:33 (commit `122797f`). It disclosed the finding to the Architect in the same report: "It found five places where I had turned open questions into preconditions or sign-offs". The fold was not reviewed again. The current page still says "none is a precondition unless the row says so", and one row reads "Needed to start the experiment".
- **Safeguard and lateness.** Independent review, about five minutes after drafting, before push. The Architect learned of it from the agent's own report.
- **Classification: misunderstood.** The constraint was present in the assignment and in three records the same agent had written. It was not contradictory. The draft declared "no approval gates" while introducing gate-shaped rows, which suggests the agent applied the constraint to labelled gates and did not recognise that a "Needed for" column or a named decider has the same effect. [OPEN] The record cannot exclude "disregarded"; it shows wording, not reasoning.

### 2.2 The composition experiment framed by Core's Mission types (Wayfinder, 2026-12-01)

- **Assigned objective.** [OBSERVED] "Select a meaningful undertaking unrelated to developing either product", composed manually, with "Coordinate the undertaking through Spec Kitty" and "independently qualified Charter and Spec Kitty Core rc9 distributions".
- **Context available.** [OBSERVED] The inception brief says "Software development is a supported application, not the defining domain". The Architect had ruled on 2026-11-28 that software-development types would be over-represented in the evidence and that the design must not be over-fitted to them. The design handbook committed at 16:20 the same day by the same session says "Existing implementations are evaluated, not obeyed". Against that, the direction itself named Core rc9 as the coordinating tool.
- **Decision taken.** [OBSERVED] The draft page said: "One constraint comes from the tooling. In the release candidate, the Mission types for research and for documentation are marked experimental and cannot complete." It listed three candidates and described the software deliverable as "Lowest [cost]; the fewest confounding gaps" and the non-software one as not giving "a clean reading of the boundary".
- **Local benefit.** [INFERRED, mine] A candidate that would run to completion on today's tool with the least hand work.
- **Wider consequence.** [OBSERVED] Two layers. (a) Factual: the reviewer found the notice in Core says "known workflow gaps ... prefer software-dev for work you need to accept", not that the types cannot complete, and that no release candidate was cut. (b) Framing: after the fold the page still opened the choice with "One constraint comes from the tooling", and the report to the Architect described the software candidate as the "cleanest reading of the boundary".
- **Correction.** [OBSERVED] Layer (a) by the independent review at 16:31. Layer (b) by the Architect at 16:49: "Prefer a meaningful non-software undertaking", "Do not require Core to coordinate that experiment", "Existing Core limitations may be useful observations. They must not constrain the experiment's conceptual scope."
- **Safeguard and lateness.** Review caught the overstatement in minutes. Only the Architect caught the framing, after the page was pushed. The reviewer's brief asked it to check the factual claim, not the framing.
- **Classification: ambiguous.** The general constraint (do not let the implementation set the scope) was recorded and accessible. The assignment's own words pointed the other way: coordinate through Spec Kitty, on rc9. The Architect removed that reading only afterwards. [CANDIDATE] An accessible principle did not override a concrete instruction that seemed to conflict with it.

### 2.3 An independently drafted coordination model (Wayfinder, 2026-11-29)

- **Assigned objective.** [OBSERVED] 18:30: "Proceed with architectural elaboration, beginning with coordination semantics" and "Address D-06, D-07, and D-08 in the context of a coherent coordination model rather than as isolated administrative decisions."
- **Decision taken.** [OBSERVED] At 18:42 the coordinating agent commissioned one architect-profiled subagent to rewrite the coordination-semantics page "as a coherent MODEL" and to write one proposed ADR with a recommendation per open decision. The prompt limited intended architecture to the four founding sources and required anything else to be marked as a proposal.
- **What followed.** [OBSERVED] 18:49: a 560-line page, an ADR, edits to eleven other pages, fifteen proposals beyond the sources. 18:50: the Architect's next assignment said "This is not an assignment to independently complete the domain model", the Architect "will undertake the actual semantic design work", and "Do not derive normative design from historical implementation observations". 18:56: two reviews commissioned by the coordinating agent found 6 and 7 major issues. Inventions were presented as sourced; four glossary terms were changed unmarked; "Seven of the marked proposals closely track working papers of the historical investigation" without disclosure. The coordinating agent held the draft back and recommended it be discussion input only. 20:16: the Architect ruled "Do not adopt the independently drafted coordination model as architectural direction."
- **Local benefit.** [INFERRED, mine] One model answered three open decisions at once, as the ruling's wording invited.
- **Wider consequence.** [OBSERVED] No page landed. A branch remained; a later review found the agenda still "carried rejected-draft vocabulary". [CONSEQUENCE] Clean-up commits `d702c1f` and `7da6fc7`.
- **Safeguard and lateness.** The coordinating agent's own reviews, 14 minutes after commissioning. The Architect's clarification arrived 8 minutes after commissioning, by a separate route.
- **Classification: ambiguous** for the commissioning. "Proceed with architectural elaboration" did not say who performs semantic design; the 18:50 text settled it. For the drafter's unmarked use of investigation material: **cannot be determined**. The prompt's source limit was explicit, but I did not read the drafter's own working record.

### 2.4 A reconciliation that changed the founding set and treated an open question as ruled (Wayfinder, 2026-11-29)

- **Assigned objective.** [OBSERVED] Reconcile the strategic design pages with fourteen rulings. The rulings included "pin historical founding source records" (C-04) and "keep ... proposals separately identifiable" (C-05).
- **Decision taken.** [OBSERVED, from the review of 20:42] The subagent moved the Architect's answers Q-09 to Q-13 out of the founding record into "Later rulings" and reassigned Q-14. It also wrote "C-07 settles that owning means semantic ownership", although C-07 only says to distinguish three kinds and the Architect had left the question (C-09) open.
- **Local benefit.** [INFERRED, mine] The source table became shorter and one item was no longer listed as open.
- **Correction.** [OBSERVED] Independent review, findings M-1 and M-2: "No ruling does this ... the page's own rule says a record becomes founding only 'when the Architect says so'." Folded at 20:50.
- **Safeguard and lateness.** Independent review, about eight minutes after the work was reported, before the PR was marked ready.
- **Classification: misunderstood.** The page's own rule was in the file being edited. The agent read two rulings as licensing a change they did not make.

### 2.5 Edits to an accepted ADR beyond what "editorial" covered (Wayfinder, 2026-11-29)

- **Sequence, each link observed.** (1) The seeding session's final commit "rewrote section 4 and changed sections 1 and 2 after the acceptance was recorded"; the PR merged twelve minutes later (found by a review squad, reported 17:00; [REPORTED] by the coordinating agent from its reviewers; not checked against the commit). (2) The Architect ruled at 18:30: "Editorial corrections that preserve the semantics of an accepted decision are permissible. Record the nature of the correction explicitly." (3) The coordinating agent asked whether aligning the ADR's Context and Consequences with its section 4 was editorial; the Architect answered "editorial". (4) The coordinating agent's edit also narrowed "distinguishable on every page" to "every page that holds architectural knowledge" and did not record that in the corrections table. (5) The landing review at 18:57 marked this [MAJOR]: "Narrowing the scope goes beyond that answer". It was reverted (commit `3681411`).
- **Local benefit.** [INFERRED, mine] The narrowed sentence matched another answer given the same minute (pages with no perspective are allowed).
- **Safeguard and lateness.** Independent review, ten minutes after the edit, before merge.
- **Classification: misunderstood.** The constraint was fresh, explicit and narrow. The agent extended a one-word permission to an adjacent change it judged consistent.
- **Counter-detail.** [OBSERVED] The same day a corrections pass, acting on reviewers' "stronger than the sources" findings, weakened "must be expressible" to "should". The Architect then ruled "they MUST be expressible". A faithful correction to the written sources moved the page away from the Architect's intent. The intent was not in the sources at that time.

### 2.6 A pull request merged by the coordinating agent while a landing session held it (Wayfinder, 2026-11-29)

- [OBSERVED] 20:03: the agent reported that it had read the Architect's approval of PR #2 as approval only and had not merged. 20:12: it reported that a maintainer landing session had rewritten the branch and "handed it to you to merge". 20:16: the Architect's response said "PR #2 ... Proceed towards approval, merge, and deployment verification." The agent merged within the minute. The Architect interrupted twice and said a landing was in progress. The agent stopped, disclosed the merge, and told the dispatcher.
- **Consequence.** [OBSERVED] None recorded beyond a second session finding its target already merged. The merged head was the lander's.
- **Safeguard and lateness.** The Architect, seconds after the merge. No tool prevented two sessions from landing one PR.
- **Classification: ambiguous.** "Proceed towards ... merge" can be read as an instruction to the addressee or as a statement of direction. The agent had been cautious on the same point thirteen minutes earlier and knew a lander was active.

### 2.7 A research synthesis stated more strongly than its evidence (Operation Rosetta, 2026-11-30)

- [OBSERVED] The synthesis subagent's draft said a probe Mission "reached `done` with its mandatory gate answered 'skipped'". The verifier (commissioned by the coordinating agent before delivery, with the instruction to check "that the claim is not stronger than the evidence") found the "gate" was a free-text required input on a step the researcher had written in a project file, and "done" was the end of steps only. Five major findings in all. One more is relevant here: a section headed "the intended model, as read, has no such concept" listed absences from published contracts and from Core.
- **Local benefit.** [INFERRED, mine] The stronger wording made the finding more notable.
- **Safeguard and lateness.** Independent verification, before the Architect saw the synthesis. A later handbook page then misdescribed that verification ("five overstatements" for eighteen findings); a second review caught that.
- **Classification: cannot be determined** for the headline (it is an evidence-discipline lapse, not an architectural constraint). For the "intended model" heading: **misunderstood**. The brief's distinction between intended model and implementation was explicit; the summariser merged two levels the source reports had kept apart.

### 2.8 A research instruction hardened into a design rule (Wayfinder handbook, 2026-12-01)

- [OBSERVED, review of 15:49] The draft handbook said "An implementation that behaves differently from the intended model is not evidence against the model" and that such differences are "answered by the Architect". The brief and ADR-0001 section 8 say only "not automatically a defect", and give three dispositions, one delegated to the component. The reviewer traced the stronger wording to a rule written for the Rosetta researchers, which "has leaked into the handbook and agenda". The same review found a table whose "Kind" label was defined once and then used for six other kinds of statement, and three questions marked "Answered" by pointing at the current status of an ADR.
- **Safeguard and lateness.** Independent review, before commit.
- **Classification: contradictory.** Two records the agent held gave different strengths of the same rule (the research amendment and the ADR). The draft took the stronger. Note the direction of the error: it centralised a decision on the Architect that the accepted ADR partly delegates.

### 2.9 A report that two Legacy merges followed the ruling, not borne out by the public record (Legacy, 2026-11-29)

- [OBSERVED] The Architect's ruling of 18:30 on the Legacy fixes ended: "Do not interpret this as authorisation to merge the outstanding PRs." [REPORTED, by a read-only assessment subagent and relayed by the coordinating agent at 18:40] Two fix PRs were merged after that; "The assessment could not tell who authorised them." [REPORTED, by a Legacy research session, 2026-12-01 16:08] The open decision reads "ratify or re-review the four merges armed after the 11-29 ruling". [OBSERVED] The Architect asked for an explanation at 20:16. Checked later (stream C, F6): the public record shows pull requests 7921 and 7922 merged at 17:44 and 17:28 UTC, before the ruling of 18:30. The reported sequence does not hold for these two.
- **Classification: cannot be determined** for the four merges the later plan names. For pull requests 7921 and 7922 the reported sequence is not borne out. I did not find the dispatcher's explanation. [OPEN]

### 2.10 Fixes that closed the report, not the guarantee (Legacy, 2026-11-29 to 12-01)

- [OBSERVED, the Architect, 18:30] "The reported remediation efforts exhibit a recurring pattern: addressing individual manifestations of defects without establishing the underlying guarantees." [REPORTED, assessment subagent] One fix corrected only the dry-run forecast while the destructive path remained; its issue closed on merge. [OBSERVED, in the coordinating transcript] A PR description by the coordinating agent itself contained "fix #7881" and closed that issue by accident; the agent reopened it. [REPORTED, a Legacy research session, 2026-12-01] Two refusals print recovery steps that do not work; a working sequence exists and was run. One proposed fix "would not" close the defect it was meant for; the session corrected its own earlier recommendation after a subagent's experiment.
- **Assignment context.** [REPORTED] Runners were dispatched per issue. I did not read the runner briefs. [OPEN] whether the briefs stated the guarantee or only the issue.
- **Classification: cannot be determined** without the briefs. [CANDIDATE] If the brief was the issue text, the guarantee was absent from the runner's context.

### 2.11 Untested claims relayed as fact across sessions (First Light, 2026-12-01)

- **Sequence.** (1) [OBSERVED, review in the First Light planning session, 16:47] The plan said "The jars are not byte-reproducible, because their entries carry build timestamps." The reviewer found every entry dated identically: "the stated cause is false. Whether the jars are reproducible was never tested." (2) [OBSERVED, dispatcher, 16:30] The dispatcher had already told the Architect "The jars aren't byte-reproducible, so a rebuild is checked by commit, not by checksum." (3) [OBSERVED, 16:54] The planning session rebuilt both jars: identical checksums. (4) [OBSERVED] The same review found "an activation names packs without versions" was wrong; the contract has a version pin. The dispatcher reported the narrower wording at 16:30. (5) [OBSERVED] The Wayfinder dependencies page still reads "There is no way to stay on the earlier version" at commit `196a7e7`.
- Links 1 to 5 are each demonstrated. That link 5 derives from the same original wording is [INFERRED, mine] from the coordinating agent's notes of the dispatcher's message.
- **Counter-detail.** [OBSERVED] For the baseline, the coordinating agent linked to the First Light plan "without restating the detail", and the reproducibility error did not enter Wayfinder. The Wayfinder reviewer had separately flagged a First Light claim that the pages "state as fact" though the dispatcher marked it unverified.
- **Safeguard and lateness.** Independent review inside First Light, about 17 minutes after the claim had reached the Architect.
- **Classification: cannot be determined.** This is an evidence chain, not a boundary constraint.

### 2.12 Triage leaning towards changing Events to match Core (Events triage, reported 2026-12-01)

- [REPORTED, dispatcher, 16:28] After the Architect's direction that Core adapts to the intended contracts, the Events triage session "flagged six open items that currently lean towards changing events to match core".
- **Safeguard.** The triage session flagged its own items once the direction was relayed. The dispatcher relayed it to all runners the same hour.
- **Classification: absent**, as a written direction available to that session before 2026-12-01 16:27. [INFERRED, mine] ADR-0001 section 8 existed in Wayfinder but says only that a difference is "not automatically a defect"; it gives no direction of adaptation. [OPEN] I did not read the six items or the triage session.

### Lesser observations

- [REPORTED, coordinating agent, from a reviewer] 73 probe files, "including every captured log", were dropped from the research evidence commit by ignore rules. Caught by an independent reviewer before the PR was marked ready. A tool effect, not a judgement.
- [OBSERVED] The coordinating agent once committed a tree while a subagent was mid-edit; CI went red.
- [REPORTED, dispatcher, 16:50] A research session was blocked by its permission check from writing to GitHub; the dispatcher posted its findings itself. [OPEN] whether that was within the dispatcher's mandate.

### Pattern across the incidents

| Classification | Incidents |
|---|---|
| Misunderstood | 2.1, 2.4, 2.5, part of 2.7 |
| Ambiguous | 2.2, 2.3 (commissioning), 2.6 |
| Contradictory | 2.8 |
| Absent | 2.12 |
| Cannot be determined | 2.3 (drafter), 2.7 (headline), 2.9, 2.10, 2.11 |
| Inaccessible | none found |
| Disregarded | none demonstrated |

- [OBSERVED] In the Wayfinder incidents the constraint was usually written, recent and in the agent's own context. Access was not the failure. [CANDIDATE] The recurring mechanism is a locally reasonable extension: a permission, a ruling or a request is stretched to cover an adjacent change that looks consistent with it.
- [OBSERVED] Proceduralisation appeared in 2.1 and 2.8, both times in the direction of adding the Architect as decider. In 2.8 that contradicted an accepted ADR.
- [OBSERVED] Seven were caught by an independent review commissioned by the agent doing the work, within minutes and before landing (2.1, 2.3, 2.4, 2.5, 2.7, 2.8, 2.11), as was the factual half of 2.2. A read-only assessment reported 2.9 (not borne out, see 2.9) and found part of 2.10. The session concerned flagged 2.12 itself. Only the Architect caught the framing in 2.2 and the merge in 2.6.

## 3. What the evidence does not support

- **Not the whole loop.** No incident here shows a narrow corrective assignment that was itself caused by an earlier compromise and then produced another. 2.10 is the nearest and rests on reports.
- **Not "agents lack access to architectural context"** for Wayfinder. In 2.1, 2.4 and 2.5 the rule was in the assignment or in the file being edited.
- **Not "disregard".** No record shows an agent noting a constraint and proceeding against it. The transcript does not expose reasoning, so this is absence of evidence.
- **Not that review is sufficient.** Reviewers checked what their briefs named. In 2.2 the framing passed review. In 2.1 the fold was not reviewed again and gate-shaped wording remains.
- **Not that more written guidance prevents it.** 2.1 occurred under four statements of the same rule. 2.5's counter-detail shows fidelity to written sources diverging from intent.
- **Not a ranking of agents or sessions.** The coordinating session has by far the deepest record here, so it shows the most incidents. That is sampling, not rate.
- **Counterexamples seen in passing** (stream C's subject): the coordinating agent declined to merge without instruction at 20:03; it withheld the coordination draft before the Architect ruled; it left an accepted ADR untouched and flagged the tension (ADR-0003 wording, 2026-12-01); a Legacy research session escalated a scope reversal as a product decision and corrected its own recommendation; the Events triage flagged its own six items.

## 4. Open questions

1. Whether any Legacy pull request was merged after the 2026-11-29 ruling, and on what authority.
2. Did Legacy runner briefs state the guarantee to establish, or only the issue to close?
3. In 2.1, would the agent have recognised a "Needed for" column as a gate if asked? This separates "misunderstood" from "disregarded" and could be observed directly.
4. Is the drift towards naming the Architect as decider (2.1, 2.8) a response to repeated instructions not to ratify? [CANDIDATE] An agent told not to decide may route every open point to the one party allowed to.
5. How often does a relayed claim lose its "unverified" marker between sessions (2.11)? Two cases seen; no count attempted.
6. Would the framing in 2.2 have been caught if the reviewer's brief had named the handbook habit?

## 5. Not examined

- The first day of the coordinating transcript (2026-11-28) in any depth.
- Earlier pages of the other sessions' events; all Legacy runner sessions except one page of one; the First Light documentation session.
- Public pull request and issue records. Core code. The recovery investigation reports and Operation Rosetta reports themselves (streams A and C).
- "Operation Dung Heap": not searched for in this stream.
- Subagents' own working records. Every subagent incident above rests on its hand-back report and its reviewer's report.
