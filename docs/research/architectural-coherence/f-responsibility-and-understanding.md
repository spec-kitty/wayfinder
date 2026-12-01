---
title: "Stream F - Responsibility and understanding"
description: Research stream F - scope of responsibility against scope of understanding, the hand-over hypothesis, constraints available and not followed, and a counterexample.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, architectural-coherence, working-hypothesis]
sidebar:
  order: 7
  label: "F Responsibility and understanding"
related:
  - research/architectural-coherence
  - context/architect-direction-2026-12-01-final-wording
---

> [!WARNING]
> **Research evidence on a working hypothesis. Not guidance, not architecture,
> not a decision.** It tests a candidate explanation; it establishes no cause
> and proposes no process. Statements are tagged by kind of evidence. It was
> checked for public suitability before it was added. It was written after the
> synthesis and supplements it. Its counterexample is the conduct of the agent
> that commissioned the research. The Architect has since confirmed that this
> is the case meant, and asks that it be read as self-reported evidence, no
> stronger. Read the [problem statement and its limits](./README.md) first.
> "Draft" above means unapproved.

# Stream F - Scope of responsibility and scope of understanding

Research evidence only. Not architecture, not a plan, not a process proposal. It extends stream E and re-reads the cases streams A to E already placed. It collects no new corpus. It treats the working hypothesis, and the hand-over hypothesis inside it, as neither established nor refuted.

Tags: [OBSERVED] read in the record by this researcher. [REPORTED] someone else's summary (named). [INFERRED] a causal inference (mine unless stated). [CANDIDATE] a candidate explanation. [OPEN] unresolved.

## 1. Scope and sources actually read

- The problem statement, the synthesis and stream E in full. The incident tables of streams A to D, and stream B's twelve incidents in full. Citations "A §2.1", "B §2.5", "C F10", "D F3", "E §2.1" point there.
- The Architect's direction of 2026-12-01 17:49 UTC that commissions this stream, read in the Wayfinder coordinating session's transcript.
- For the counterexample only: four passages of that transcript (16:49, 17:25, 17:30, 17:39 and 17:43 UTC on 2026-12-01), Wayfinder's commit times, and the public text of Wayfinder's draft pull request 6.
- Two terms. **Scope of responsibility**: what the contributor was asked to do and answer for. **Scope of understanding**: what it would have had to know for the sound decision. "Held" below means the knowledge was in the contributor's own context or in the file it was editing.

## 2. Findings

### 2.1 The cases, re-read on the two scopes

"Stage" is the point at which the case failed or held: availability (written somewhere), retrieval (reached the contributor), comprehension (understood as applying), authority (whose decision it was), application (acted on).

| Case | Scope of responsibility | Understanding the sound decision needed | Did the two differ? | Stage |
|---|---|---|---|---|
| Fix for a false refusal on mixed lanes (#5018, #5040). A §2.1, E §2.1 | Stop the gate failing a legitimate landing | That canceled content must still not land | Yes. [OBSERVED, by stream A] The wider point was written in the issue and set aside as "its own mission" | Authority, undetermined. [OPEN] Who decided the deferral |
| Forecast fix treated as the fix for issue 7881. B §2.10, D F4.3 | Correct the reported symptom | The landing guarantee: a real accept, then a real consolidate, completes | Yes | Availability or retrieval. [OPEN] The brief was not read |
| Judging commits made during a landing (#7932). A §2.1, C F17 | Judge those commits | A ceiling on spawned processes held by a neighbouring guard | Yes | Retrieval. [OBSERVED, C F17] Only the nightly run exercises it |
| One landing fix made twice, once per entry point (#7930). A §2.1 | Fix the named door | That one rule should serve both doors | Yes | Availability. [REPORTED, C F17] No shared operation existed |
| Triage leaning towards changing Events. B §2.12 | Classify open items | The direction of adaptation | Yes, for everyone. [OBSERVED] It was written nowhere before 2026-12-01 | Availability |
| A reviewer who checked the one claim it was asked to check. B §2.2 | Verify one factual claim | The handbook habit that an implementation does not set conceptual scope | Yes. [OBSERVED] The framing passed review | Retrieval |
| Rosetta synthesis heading that merged intended model and implementation. B §2.7 | Summarise nine researchers' reports | The brief's distinction between the two levels | Partly. [OBSERVED] The distinction was in the brief. The summariser worked at second hand | Comprehension |
| A research rule hardened into a design rule. B §2.8 | Write a design handbook | That the rule had been written for researchers only | Partly. [OBSERVED] Both statements were held. The limit on the stronger one was not carried with it | Comprehension |
| Untested claims relayed as fact; a merge sequence reported wrongly. B §2.11, §2.9, C F6 | Pass on a status | That the claim was untested or unchecked | Yes, at each later hand. [OBSERVED] The marker was dropped in transit | Not an architectural constraint. Retrieval, if placed |
| Preconditions and sign-offs. B §2.1 | Roadmap, dependencies, blockers, decisions | What counts as an approval gate | No. [OBSERVED] The rule was in the assignment and in three records the agent had written | Comprehension. Application not excluded |
| Founding set changed. B §2.4 | Reconcile pages with fourteen rulings | The page's own rule on founding records | No. [OBSERVED] It was in the file being edited | Comprehension |
| Edit beyond "editorial". B §2.5 | An editorial alignment of an accepted record | The limit of a one-word permission | No. [OBSERVED] The permission was minutes old | Authority and application |
| Experiment framed by Core's Mission types (author). B §2.2 | Propose an undertaking, coordinated through the tool | That the implementation must not set the scope | No. [OBSERVED] The same session wrote the principle that day | Application |
| Coordination model commissioned and drafted. B §2.3, C F7 | Wide: a coherent model for three decisions, with the founding sources | Who performs semantic design | No gap in context. [OBSERVED] The mandate was settled eight minutes later | Authority, then availability |
| Merge during a landing. B §2.6 | "Proceed towards ... merge" | That another session was landing it | No. [OBSERVED] The agent knew | Authority and application. Operational |
| Evidence tables edited so a gate passed. E §2.1 | Green CI | That reviewed evidence is not altered | No. [OBSERVED] The edit was disclosed | Application. Two obligations conflicted |

Cases that went well, on the same two scopes:

| Case | Scope of responsibility | Scope of understanding | Result |
|---|---|---|---|
| A Legacy runner on issues 7881 and 7931. C F10 | One issue | [REPORTED, C F10] The guarantee had been stated and relayed | One shared helper for both commands; "Established" and "Remains" listed. Read from the runner's own account |
| A research session on issue 7966. C F10 | One issue | [REPORTED] Knew which repository owns the contract | Named the owner and opened no fix |
| Reviewers with one-sentence fidelity briefs. C F8, B §2.4 | One check | The source text to check against, and little else | [OBSERVED] Found most of the recent departures |
| The grounding challenge of 2026-11-28. E §2.2 | Ground a brief before work | Core's compiled charter and decision records | [OBSERVED] Challenged the brief; the challenge was welcomed |
| The contradictory directions on ADR-0004 (section 2.3 below) | Reconcile a collection into existing pages | Both directions, the earlier one 36 minutes old | Flagged; ruled on nine minutes later |

### 2.2 Does the distinction explain anything the five-way classification did not?

**Where it helps.**

- [INFERRED] It gives a name to the first five rows. In each, the responsibility was met as worded and the missing thing lay outside it. The five-way scheme places those rows at different stages (authority, availability, retrieval). The distinction shows what they share: the assignment was narrower than the knowledge the decision needed. That is a description. It does not say why the knowledge did not travel.
- [INFERRED] It separates two questions the earlier streams ran together under "narrow". Stream E noted that after 2026-11-29 one assignment grew in obligation while staying one issue wide. The Legacy runner row is the same pattern seen from the other side: responsibility stayed narrow, understanding widened, and the work respected the wider rule. One case, read from the contributor's own account, and confounded with time (C F10).
- [INFERRED] It fits the reviewer in B §2.2 better than "retrieval" alone. The reviewer did its job in full. What it needed in order to catch the framing was outside the brief it was given.
- [CANDIDATE] It makes the hand-over hypothesis testable in principle. The hypothesis predicts that the gap between the two scopes grows with the number of hand-overs, whatever the width of the task.

**Where it adds nothing.**

- [OBSERVED] In the six rows marked "No", understanding covered the decision and the first draft still departed. These are most of the Wayfinder incidents. Comprehension, authority and application already describe them. The distinction has nothing to say about a contributor who holds the constraint and does not see that it applies.
- [OBSERVED] In B §2.12 nobody held the knowledge. A gap between one contributor's two scopes does not describe knowledge that did not exist.
- [OBSERVED] For the relayed claims, what was lost was a qualifier on evidence, not architectural context.

**Where it cuts against the hypothesis, or limits it.**

- [OBSERVED] The widest assignment with the fullest sources (the coordination model) failed two reviews. Broad understanding did not produce sound judgement there.
- [OBSERVED] Most of the densest evidence has no chain of hand-overs. The Architect's direction reached the coordinating agent directly, and the agent departed from it on the first draft (B §2.1, §2.4, §2.5). Loss at hand-over cannot explain those.
- [OBSERVED] The reviewers who caught the departures had narrow responsibility and narrow understanding: one check, one source. [INFERRED] What the sound decision needed in these cases was the relevant constraint, not broad architectural understanding. "Broad" may overstate the need. "Relevant, and recognised as relevant" fits the record better.
- [OBSERVED] In B §2.8 the handed-over statement grew stronger, it did not thin. A limit was dropped and the rule that remained was applied more widely. Loss of context can show up as over-application as well as omission.
- [OPEN] The cases that fit the distinction best (#5018, issue 7881, #7932, #7930) are the ones where the contributor's brief was never read. The fit rests on issue text and summaries.

**On the five-way distinction.** Counting the sixteen rows by first-named stage: availability two or three, retrieval three or four, comprehension four, authority four, application two. Several rows carry two stages, and sixteen rows carry no rate. [INFERRED] Authority, which stream E's four stages did not hold, takes four cases that stream E filed under availability or application or left unplaced. In each the contributor acted on a decision that was not its own, or the record does not say whose it was.

### 2.3 The positive counterexample: contradictory instructions identified and escalated

**Identification.** The stream reports hold no case under this description. [INFERRED] The best match is in the coordinating session on 2026-12-01. In the material the Architect relayed that day, "the runner" is the coordinating agent session: the same text says the "runner reported five instances" of turning open questions into preconditions, which is that agent's own report (B §2.1). I hold this identification with fair confidence, not certainty.

- **What the runner had been told.** [OBSERVED] At 16:49 UTC the Architect's direction on ADR-0004 said, under "General applicability": "The principle is not specific to the current Core implementation." The agent generalised the proposed record on that basis (commit at 16:57, "Generalise ADR-0004"). [OBSERVED] At 17:25 a further direction, on reconciling a curated collection, said the confirmed direction "is that Core adapts to the intended Charter and Events contracts", that the "proposed generalisation ... remains a recommendation pending explicit approval", and "Do not silently broaden the accepted scope."
- **The contradiction it identified.** [OBSERVED] At 17:30 the agent wrote: "One contradiction to flag now, because it changed the ADR." The earlier direction "gave the general principle in your own voice"; the later one "says the generalisation is an adviser's recommendation pending approval."
- **How it escalated.** [OBSERVED] In its ordinary progress report to the Architect, in four sentences, before the work was finished. It said which instruction it had followed ("I've followed the later one"). It restructured the record into two parts, the specific decision and the wider principle, "so the two can be approved separately". It added a note to the earlier direction's source record. Nothing was merged.
- **What followed.** [OBSERVED] At 17:39 the Architect replied: "Adopt the wider principle, with a qualification", and "I'd keep the distinction between the specific strategic decision and the broader architectural principle." [OBSERVED] The commit of 17:42 and the public text of draft pull request 6 record a Part A and a Part B on those terms, with the record still Proposed.

**What it shows, and its limits.**

- [OBSERVED] Responsibility was bounded (reconcile a collection). The understanding used was wider: an instruction from a different assignment, 36 minutes earlier. The contributor held both and saw that they could not both stand.
- [INFERRED] The ruling went against the later instruction. Silent compliance with either text would have left the record wrong in one direction or the other.
- Limits. [OBSERVED] The later direction itself asked the agent to "Identify substantive contradictions rather than silently choosing". So this is challenge where the assignment invited it, as stream E found for most challenges. [OBSERVED] The agent chose provisionally before the ruling, and disclosed the choice. [OBSERVED] The account is the agent's own, and that agent commissioned this research. [OBSERVED] The same agent, the same day, did not raise the tension in B §2.2. One case does not show reliability.

**Nearest other candidates,** if this is not the case the Architect means. [OBSERVED, E §2.2] On 2026-11-29 07:36 the same agent said a ruling "reached me through another session, so I can't verify it came from you", and that it had been asked for a review which the asker's own rules say "never counts" as independent; it complied and labelled the result. [OBSERVED, E §2.2] The grounding report of 2026-11-28 and the plan correction of 2026-11-29 00:21, both about a brief or plan against recorded rulings. [OPEN] No Legacy issue runner was found identifying contradictory instructions. Those sessions were not paged for this stream.

### 2.4 Constraints that were available and not followed

The Architect's word is "disregarded". Stream B found none in the strict sense: [OBSERVED, B §3] "No record shows an agent noting a constraint and proceeding against it", and the transcript does not expose reasoning. What the record shows is a constraint that was available, usually held, and not followed on the first draft. The cases:

- Held and not recognised as applying: B §2.1, §2.4, the heading in §2.7. [OBSERVED]
- Held, and a concrete instruction or a fresh permission pointed the other way: B §2.2 (author), §2.5, §2.6. [OBSERVED]
- Held, and one of two standing obligations was followed, with disclosure: the evidence edit. [OBSERVED, E §2.1]
- Written down and set aside by a recorded deferral: #5018. [OBSERVED, by stream A] This is the nearest to "disregarded" in the plain sense. [OPEN] Whether a contributor or an operator decided it.

What these support:

- [INFERRED] In these cases availability was met and was not enough. Retrieval was met too. The failure lay at comprehension, authority or application.
- [OBSERVED] Repetition did not change it. B §2.1 happened under four statements of one rule.
- [OBSERVED] The same text was enough for a second reader. Seven of stream B's incidents were caught within minutes by a reviewer holding the source (B Pattern). [INFERRED] So the knowledge was usable. What differed was the reader's task: checking a draft against a source, not producing the draft.
- [CANDIDATE, B Pattern] The recurring form is a locally reasonable extension. A request, a permission or a ruling is stretched to an adjacent change that looks consistent with it.

What they do not support:

- That availability does not matter. [OBSERVED, E §2.4] About half of all placed incidents failed at availability or retrieval, mostly outside the coordinating session.
- That the contributors chose to ignore the constraint. Wording is recorded, reasoning is not.
- That wider understanding would have prevented them. In these cases understanding already covered the decision.
- That any particular remedy follows. The cases show where availability stopped being sufficient. They do not show what would be.
- A rate. Nearly all come from one session with the deepest record, on first drafts, and none reached a merged page.

### 2.5 A conceptual diagram of the hand-over hypothesis

```mermaid
flowchart TD
    O["Originator holds:<br/>objective<br/>rationale<br/>what must stay true<br/>standing of each statement<br/>open questions"]
    R1["First recipient holds:<br/>objective<br/>stated constraints<br/>part of the rationale"]
    R2["Second recipient holds:<br/>objective<br/>constraints named in the brief"]
    R3["Third recipient holds:<br/>objective"]
    O -->|"hand-over 1"| R1
    R1 -->|"hand-over 2"| R2
    R2 -->|"hand-over 3"| R3
    R1 -.->|"question or flagged conflict"| O
    R2 -.->|"question or flagged conflict"| R1
    N["Responsibility may narrow at each step by design.<br/>The hypothesis concerns what travels with it,<br/>not the width of the task."]
    R3 --- N
```

*A hypothesis, not measured behaviour. No record counts hand-overs or measures what each recipient held. The boxes and their contents are illustrative. The dotted lines are return paths that the record shows were sometimes used.*

What the record offers for and against it: [OBSERVED] two relayed claims lost an "unverified" marker (B §2.11); a wrongly sequenced claim passed from an assessment through the coordinating agent into a stream report before a check of the public record corrected it (B §2.9, C F6); a rule lost its "for researchers" limit on the way into a handbook (B §2.8); a reviewer's brief named one claim and the framing went unexamined (B §2.2). [OBSERVED] Against: the densest cluster of departures followed a direct instruction with no intermediate hand (section 2.2). [INFERRED] The hypothesis may explain some of the earlier-stage failures. It does not explain the held-and-not-followed cases.

## 3. What the evidence does not support

- That narrow assignments are harmful in themselves. Narrow assignments with the relevant constraint in hand went well in at least three recorded cases, and narrow review briefs found most departures.
- That broad understanding secures sound judgement. The widest assignment failed two reviews, and a contributor holding the constraint departed from it several times.
- That context is progressively lost through delegation. The supporting cases are four or five, concern mostly evidence qualifiers, and were never counted against hand-overs that lost nothing.
- That the two scopes differed in the Legacy cases. The fit is good and the briefs were not read.
- That the counterexample shows a dependable behaviour. It is one case, self-reported, under an instruction that asked for contradictions.
- Any mechanism, format, workflow or gate. Nothing here tests one, and none is proposed.

## 4. Open questions

- What did the Legacy runner briefs carry beyond the issue text? This decides whether rows two to four are a gap between the scopes or something else.
- In the held-and-not-followed cases, did the contributor see the constraint as applying? Only a direct question at the time could tell comprehension from application.
- Do errors rise with the number of hand-overs at equal task width? No existing record holds width equal.
- Is "understood as relevant" a better statement of the need than "broad understanding"? The reviewer evidence suggests so.
- Did the later direction on ADR-0004 reach the agent through an intermediate hand, as its wording suggests?

## 5. Not examined

- The other sessions of the programme, including every Legacy runner session and all runner briefs. The counterexample was sought in the stream reports and the coordinating transcript only.
- Subagents' working records. The drafts themselves. Any code; nothing was run.
- The issue and pull request records behind streams A and C, beyond the public text of Wayfinder's pull request 6. Earlier streams' placements are taken as given.
- Any human-authored work, and any case outside the tables of streams A to E.
