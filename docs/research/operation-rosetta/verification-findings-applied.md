---
title: "Verification findings to fold into 00-synthesis.md"
description: Historical record - the eighteen verification findings in the form in which they were applied to the Operation Rosetta synthesis.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 14
  label: "Verification findings as applied"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** The list of verification findings as handed to the synthesis author.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# Verification findings to fold into 00-synthesis.md

Apply every item. Use the corrected wording given. Where a phrase recurs (sections 1, 3, 6.3, 6.5), fix every occurrence.

1. [MAJOR] "Mandatory gate skipped, Mission reached done" is stronger than the evidence (§1 item 7, §6.5 row 9, §6.3 first bullet).
   Facts: the "gate" is a `requires_inputs: [libel_clearance_ref]` free-text input on a step the researcher wrote; not a guard, not a Charter-declared obligation. The step lives in a project-layer file `proj/.kittify/missions/book-publication/mission.yaml`; the org pack's `missions/book-publication/` holds only templates; two hand-written project-layer step contracts were also needed. The gate did block until a value was given (`decision_required`). Nothing links it to the required directive. `done` is the `spec-kitty next` terminal state ("All mission steps completed"); no work packages, review, accept or consolidate. Answer recorded with `actor_id: claude, actor_type: human`.
   Use: "A publishing Mission, run from a project-layer mission definition written for the probe, reached the runtime's terminal state `done` after its required-input step `libel-clearance` (a free-text `requires_inputs` value, the only gate form available to a custom type) was answered "skipped, schedule is tight"; no libel report existed and nothing checked the answer's content or who gave it. Work packages, review, accept and consolidate were not exercised [IMPL, Core runtime, installed CLI f6b0050689]."
   §6.3: "...written as an org pack plus a project-layer mission definition and two project-layer step contracts, registered, activated and run to the runtime's terminal state".

2. [MAJOR] §3.1 presents contract-level and consumer-level absences as absences from the intended model. Retitle §3.1: "No such concept found in the documents and contracts read (each row says which was read)". Move L5 to §3.2 as: "No published contract links a required directive to evidence before a transition; the pieces (guard, blocking artifact, must-have item) exist separately [INFERENCE, R6 §4]. No role or authority on a decision input in the CLI [CONSUMER]." Note ADR-0050 and ADR-0054 (Accepted) decide guards on transitions. Re-check every other row in §3.1 against the same rule and move any that are contract or consumer level.

3. [MAJOR] §1 item 8 "A running Mission is not pinned to a charter, in intent or in code" answers what §7 leaves open. Use: "No per-Mission charter is decided (ADR-0033 d4) and service reads are live by design (ADR-0011); no document read states what a Mission in flight should see when governance changes [UNCERTAIN, R4 F3]. Core pins nothing per Mission [IMPL]." Note ADR-0033 d6 and d7 decide project-level version pins and opt-in upgrades.

4. [MAJOR] §1 item 3 words a Java result as observed. Use: "open-packs CI is configured to gate HEAD packs on the Java `pack-doctor` and service registration (workflow read, not run; CI pins charter f6f21e4c0, not the inspected acb4b140b) [INFERENCE]; three of 19 HEAD packs were refused by Core's validator [IMPL, probe]." Likewise tag "the only live consumer of the service is open-packs CI" as [INFERENCE, from CI configuration].

5. [MAJOR] "replaced a required directive" (§1 item 7, L25). It is a field-level merge. Use: "A project file with the same id overrode fields of a required org directive (tool message: 5 fields replaced, 6 inherited), including `enforcement`; `charter org remove` removed the floor with the pack [IMPL, R6 F5; outputs quoted in R6, not captured to disk]." Also state in §8 that the deactivation-refusal, shadow and org-remove outputs were quoted in R6 but not captured to disk (the error code exists at core `deactivate.py:366`).

6. [MINOR] §1 item 9 and L26: Core `src/charter/activation/context.py:328` also gives the full render to an action whose node is declared. Use: "...only for the four bootstrap action names or an action whose node is declared in the graph; the probe found no way to declare one from an org pack (refused) and did not explore the project graph layer."

7. [MINOR] §1 item 9, L27: say "custom (non-built-in) mission type", not "pack-defined"; only `journal-issue` had a pack-supplied `mission-runtime.yaml` and it was advanced two steps.

8. [MINOR] §1 item 3 "disjoint": use "largely incompatible (8 of 56 files valid under both; 12 invalid, 33 retired by name, 3 payload)" and add that the verdict comes from R6's own classifier approximating the service's `file-kinds.yaml`.

9. [MINOR] §1 item 8: use "No Mission `meta.json` or status event carries a charter identity (by grep, not an exhaustive schema read); the only governance digest is the Op record's 16-hex hash of rendered text."

10. [MINOR] §2 row "deactivating a required item is refused": add "(Core's refusal reads `org-charter.yaml` required lists, a file the service contract retires; the decided mechanism is the must-have preset floor)".

11. [MINOR] §6.2 ADR-0014 row: use ADR-0014 d7's wording "Nothing creed-related gates the cutover".

12. [MINOR] State partial supersession wherever these ADRs are cited as decisions, and in §0/§6.2: ADR-0011 superseded in part by 0034 and 0038; ADR-0012 in part by 0030 and 0031; ADR-0013 and ADR-0020 in part by 0033; ADR-0014 in part by 0028 (D-2 only); ADR-0017, 0025 and 0027 in part by 0028. All are Accepted.

13. [MINOR] §0 claims "Every statement carries a tag" and "adds no claim the reports do not carry": change to "Most statements carry a tag and a pointer; the bold headline sentences in section 1 are the synthesiser's summaries [INFERENCE]". Delete the §6.1 lead-in "Each was found coherent by the report cited". Tag the untagged §5 rows, §6.3 bullets and the §6.4 "Borderline items" bullet.

14. [MINOR] Tags: §1 item 5 "98% of 1,834 authored edges" is [IMPL, pack sources], and add "in the service as read" to the six-relations statement. §5 Session 2.5 "[IMPL, changelog]" becomes "[DECISION, ADR-0050 d17 amendment; service not run]". §4.1 "Actual today" column: add "per source/contract, not run" to every Charter-service cell.

15. [MINOR] Leading questions in §7. Q10: "Is removal by a derived pack (ADR-0030) intended to be built?" Q14: "Is the closed `builtin:` guard list in the Charter contract intended?" Q32: drop "for tensions meant to stay live". Q36: "Is term-level provenance intended to be absent?" Q29: drop "silent". Re-read all questions for the same fault.

16. [MINOR] §7 says "consolidated and de-duplicated" but drops questions. Add the missing ones (R2 Q7, Q10, Q11; R5 Q7; R7 Q4, Q7, Q8, Q9; R8 Q10; R9 Q8) in a final short group "Further questions raised by single reports", or merge them, and say how many questions each report raised and how many are carried.

17. [MINOR] A20: add R7's caveat: "ADR-0050 d26 sits under 'recommended defaults ... pending ruling' with no amendment note; whether ADR-0053 ruled on it was not checked."

18. [MINOR] §8: "later-declared pack wins" comes from R1 F7 and D6 (citing the Charter's `divergences.yaml`), not R4.

Additional confirmed facts you may state in §0: the installed CLI commit f6b0050689 is not an ancestor of the pinned core 5b8f2318c (85 files differ); Core's pack pin a79c36318 is 50 commits behind open-packs HEAD.

Verified against primary sources (you may add a short "independently re-checked" note in §0 listing these): service not in Core's run-time path; three-value pack level; mission-type schema vs ADR-0050; Core lanes are code; BOOTSTRAP_ACTIONS at context.py:119; no value/impact/creed/ethos in any schema, Java or pack; ADR-0049 status and d12; no charter revision on Core records and both digest fields in the contract; pack composer staleness; counts (relations 14 and 15, 1,834 edges, kinds 17 vs 13, 33 of 56). Not re-counted: "six relations with computed semantics".
