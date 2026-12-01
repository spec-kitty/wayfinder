---
title: "Independent verification report"
description: Historical record - the independent verifier's report on the first draft of the Operation Rosetta synthesis, with eighteen findings and a table of checked claims.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 13
  label: "Verification report"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** The independent verifier's report on the first draft of the synthesis.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# Independent verification report

The report of the independent verifier on the first draft of the synthesis, as returned to the coordinating session on 2026-11-30. Unedited apart from removing the delivery wrapper and indentation. Its eighteen findings were applied to the synthesis; see findings-applied-to-synthesis.md.

Adversarial verification of `/tmp/claude-0/-home-user/8e7878bc-ed16-58f9-9a0e-caec07f98b23/scratchpad/rosetta/reports/00-synthesis.md`. Nothing was edited. I read primary sources at the pins, the probe artefacts, and about 25 synthesis statements against R1 to R9. The deactivation and shadowing probes were not re-run (read-only), so those two rest on code-path checks only.

## Findings

**1. [MAJOR] The "mandatory gate skipped, Mission reached done" headline is stronger than the evidence.** It appears in §1 item 7, the §6.5 row 9 and the §6.3 first bullet.
- Quoted: "A publishing Mission reached `done` with its mandatory gate answered "skipped" and no report on disk [IMPL]"; "A publishing house was written as a pack, registered, activated and run as a Mission to `done`".
- The captured run confirms the event: `probe/publishing/logs/g8..g15.json` and `proj/kitty-specs/glass-harbour-01M8PAST/decisions.events.jsonl`.
- The "gate" is a `requires_inputs: [libel_clearance_ref]` free-text input on a step the researcher wrote. It is not a guard and not a Charter-declared obligation.
- That step lives in a project-layer file, `proj/.kittify/missions/book-publication/mission.yaml`. The org pack's `missions/book-publication/` holds only templates. Two hand-written project-layer step contracts were also needed.
- The gate did block until a value was given (g8 to g10 return `decision_required`). Nothing links it to the required directive.
- `done` is the `spec-kitty next` terminal state ("All mission steps completed"). There were no work packages, no review, no `accept` and no `consolidate`.
- The answer was recorded with `actor_id: claude, actor_type: human`.
- Corrected wording: "A publishing Mission, run from a project-layer mission definition written for the probe, reached the runtime's terminal state `done` after its required-input step `libel-clearance` (a free-text `requires_inputs` value, the only gate form available to a custom type) was answered "skipped, schedule is tight"; no libel report existed and nothing checked the answer's content or who gave it. Work packages, review, accept and consolidate were not exercised [IMPL, Core runtime, installed CLI f6b0050689]."
- For §6.3: "…written as an org pack plus a project-layer mission definition and two project-layer step contracts, registered, activated and run to the runtime's terminal state".

**2. [MAJOR] §3.1 presents contract-level and consumer-level absences as absences from the intended model.** The heading reads "Conceptual (the intended model, as read, has no such concept)".
- L5 cites R6 §4, whose own heading is "Unsupported concepts (no place in the contracts as published)". R6 adds: "The pieces exist separately on the service side (guard, blocking artifact, must-have preset item) and are not linked to a directive."
- ADR-0050 (Accepted) and ADR-0054 (Accepted) decide guards on transitions.
- L1 and L6 are tagged [CONTRACT].
- This conflicts with the brief's rule that an implementation limitation is not evidence against the model.
- Corrected wording: move L5 to §3.2 as "No published contract links a required directive to evidence before a transition; the pieces (guard, blocking artifact, must-have item) exist separately [INFERENCE, R6 §4]. No role or authority on a decision input in the CLI [CONSUMER]."
- Retitle §3.1: "No such concept found in the documents and contracts read (each row says which was read)".

**3. [MAJOR] §1 item 8 answers a question that §7 Q17 leaves open.**
- Quoted: "A running Mission is not pinned to a charter, in intent or in code."
- R4 F3 is [UNCERTAIN]: "No charter document read states what a Mission already in flight should see".
- ADR-0033 d6 and d7 (Accepted) do decide project-level version pins and opt-in upgrades.
- Corrected wording: "No per-Mission charter is decided (ADR-0033 d4) and service reads are live by design (ADR-0011); no document read states what a Mission in flight should see when governance changes [UNCERTAIN, R4 F3]. Core pins nothing per Mission [IMPL]."

**4. [MAJOR] §1 item 3 words a Java result as observed.**
- Quoted: "Packs at open-packs HEAD pass the Java authority … [IMPL]".
- Nobody ran `pack-doctor` or the service. R5 F4 infers this from the open-packs CI configuration, which pins charter `f6f21e4c0`, not the inspected `acb4b140b`.
- Corrected wording: "open-packs CI is configured to gate HEAD packs on the Java `pack-doctor` and service registration (workflow read, not run; CI pins charter f6f21e4c0) [INFERENCE]; three of 19 HEAD packs were refused by Core's validator [IMPL, probe]."
- The same applies to "The only live consumer of the service is open-packs CI [CONSUMER]". Tag it [INFERENCE, from CI configuration].

**5. [MAJOR] §1 item 7 and L25: "replaced a required directive" is not what the tool reported.**
- Quoted: "A project file with the same id replaced a required directive".
- R6 F5 quotes "project shadowed org (5 replaced, 6 inherited)". Core's message at `src/charter/offering/base.py:79` counts fields. This is a field-level merge, not whole replacement.
- No captured output for the shadow, the `org remove` or the deactivation refusal exists under `probe/`. The project now has the pack registered and no shadow file.
- Corrected wording: "A project file with the same id overrode fields of a required org directive (tool message: 5 fields replaced, 6 inherited), including `enforcement`; `charter org remove` removed the floor with the pack [IMPL, R6 F5; outputs quoted in R6, not captured to disk]."

**6. [MINOR, borderline MAJOR] §1 item 9 and L26 drop a qualifier that R6 F3 carries.**
- Quoted: "Full guidance text is returned only for the action names `specify, plan, implement, review`".
- Core `src/charter/activation/context.py:328` reads `if normalized not in BOOTSTRAP_ACTIONS and not _action_node_declared(...)`. A declared action node also gets the full render.
- R6 §7 says project-layer declaration was "not explored".
- Corrected wording: "…only for the four bootstrap action names or an action whose node is declared in the graph; the probe found no way to declare one from an org pack (refused) and did not explore the project graph layer."

**7. [MINOR] "pack-defined mission type" in §1 item 9 and L27.** The Mission that ran to the end used a project-layer definition; only `journal-issue` has a pack-supplied `mission-runtime.yaml`, and it was advanced two steps. Use "custom (non-built-in) mission type".

**8. [MINOR] "disjoint" in §1 item 3.** `svc-validate-clipack.txt` shows 8 valid, 12 invalid, 33 retired, 3 payload; directives and tactics validate on both sides. Use "largely incompatible (8 of 56 files valid under both)". Add that the verdict comes from R6's own classifier approximating `file-kinds.yaml`.

**9. [MINOR] §1 item 8: "No Mission record or event cites the governing charter".** R4 F16 records `governance_context_hash` on Op records, and R4 F15 is "by grep, not an exhaustive schema read". Use: "No Mission `meta.json` or status event carries a charter identity; the only governance digest is the Op record's 16-hex hash of rendered text (L29)."

**10. [MINOR] §2 row "Requirement: deactivating a required item is refused".** It joins two different mechanisms. Decided is the must-have preset floor. Live in Core is `required_<plural>` in `org-charter.yaml`, which the service retires (R1 F5, R6 D6). Add: "(Core's refusal reads `org-charter.yaml` required lists, a file the service contract retires)".

**11. [MINOR] §6.2 row "0014 …: Creed data reaches the API after the cutover and gates nothing".** ADR-0014 d7 says "Nothing creed-related gates the cutover". Use that wording.

**12. [MINOR] Partial supersession is not stated, though the brief says "always state that status".** §0 and §6.2 say "Accepted unless stated".
- ADR-0011: superseded in part by 0034 and 0038.
- ADR-0012: in part by 0030 and 0031.
- ADR-0013 and ADR-0020: in part by 0033.
- ADR-0017, 0025 and 0027: in part by 0028.
- All ADRs I checked are Accepted, so no [DECISION] tag is wrong.

**13. [MINOR] §0: "Every statement carries a tag and a pointer" and "adds no claim the reports do not carry" are untrue as written.** Untagged: all twelve bold headlines in §1, several §5 rows, the §6.4 "Borderline items" bullet and the §6.3 bullets. The §6.1 lead-in "Each was found coherent by the report cited" is in no report. Delete that sentence and change §0 to "Most statements carry…; headline sentences are the synthesiser's summaries [INFERENCE]".

**14. [MINOR] Tag errors.**
- §1 item 5: "98% of 1,834 authored edges [CONSUMER]". open-packs is pack content; R2 itself tags [CONSUMER], so this is faithful but wrong. Use [IMPL, pack sources].
- §5 Session 2.5: "[IMPL, changelog]" is a changelog claim that ADR-0050's 2026-11-03 amendment decides. Use "[DECISION, ADR-0050 d17 amendment; service not run]".
- §1 item 5: add "in the service as read", since R2 F2 limits the judgement to the service.
- §4.1 "Actual today" column states service behaviour as [IMPL] ("registers whole packs", "composes a step prompt"). Add "per source/contract, not run".

**15. [MINOR] Leading questions in §7.**
- Q10 "…still intended, given it has no representation?" uses an implementation gap as an argument. Use: "Is removal by a derived pack (ADR-0030) intended to be built?"
- Q14 "compatible with an engine that does not know software-development vocabulary?" presupposes the answer. Use: "Is the closed `builtin:` guard list in the Charter contract intended?"
- Q32 "for tensions meant to stay live". Drop the clause.
- Q36 "is the loss … acceptable". Use: "is term-level provenance intended to be absent?"
- Q29 "silent slot replacement". Drop "silent".

**16. [MINOR] §7 claims "Consolidated and de-duplicated" but drops questions without saying so.** Missing: R2 Q7, Q10, Q11; R5 Q7; R7 Q4, Q7, Q8, Q9; R8 Q10; R9 Q8. Add them or state the omission.

**17. [MINOR] A20 drops R7's caveat.** R7 D8 says "I did not check whether ADR-0053 ruled on d26". I confirmed d26 sits under "recommended defaults … pending ruling" with no amendment note in ADR-0050; ADR-0053 was not checked.

**18. [MINOR] §8 attributes "later-declared pack wins" to R4.** The source is R1 F7 and D6, citing the Charter's `divergences.yaml`.

No recommendation, design proposal or winner-picking was found. L10's `submachine` statement is an ADR amendment and checks out. "Doctrine" appears only in L30 as a legacy name.

## A-table

| # | Claim | Verdict |
|---|---|---|
| 1 | Java service not in Core's run-time path | CONFIRMED. `policies.py:58` has `launchable=False`; `pins/` holds only `read-service.source.yaml`; no generated client. |
| 2 | Pack level is a closed three-value set | CONFIRMED. `PackLevel.yaml` enum, Java `PackLevel` (three constants), Core `kernel/pack_tiers.py:71` `Literal`. |
| 3 | Schema is a linear list; ADR-0050 decides a state machine | CONFIRMED. Schema is closed with no transitions, guards or submachine. ADR-0050 is Accepted 2026-11-02; line 403 "Nothing below is applied in this record"; lines 325 and 328 carry both field names. |
| 4 | Core lanes are code | CONFIRMED. `status/wp_state.py` state classes and `models.py:29` `Lane`; no reader of lifecycle or guard files. |
| 5 | Probe Mission done with gate "skipped" | OVERSTATED. See finding 1. |
| 6 | `BOOTSTRAP_ACTIONS` is four names | CONFIRMED at `context.py:119`. The "only" is OVERSTATED; see finding 6. |
| 7 | No value set, impacts, creed or ethos anywhere | CONFIRMED. No schema property, no non-test Java, no pack content; `impacts` appears only as a retired relation name. ADR-0014 is "Accepted; superseded in part by ADR-0028" (D-2 only); ADR-0028 is Accepted. |
| 8 | ADR-0049 status and d12 | CONFIRMED. Accepted 2026-11-02; line 159 "is two terms, and is no conflict"; d14 advisory. |
| 9 | No charter revision on Core records; contract has both fields | CONFIRMED for `meta.json` and events in the probe; `revision` and `governanceFingerprint` are in the contract; no Core use. Caveat: finding 9. |
| 10 | Deactivation refusal; same-id project override | Refusal: COULD NOT VERIFY the output (not captured); the error code exists at `deactivate.py:366`. Override: OVERSTATED; see finding 5. |
| 11 | Pack composer staleness | CONFIRMED. `server/cli/validate.go:63` shells `spec-kitty doctrine pack validate`; `interpreter.go:121` runs `import os, doctrine`; the command and module are absent at the pin and in the installed CLI. |
| 12 | Counts | Relations 14 and 15, shared 12: CONFIRMED (contract `Relation.yaml` lists 13). 1,834 edges and 98%: CONFIRMED by recount (top five total 1,798). Kinds 17 vs 13: CONFIRMED. 33 of 56: CONFIRMED against the capture. "Six with computed semantics": not re-counted; I confirmed `APPLIES`, `REJECTS` and `IMPLEMENTED_BY` appear only in `Relationship.java`. |

Also confirmed: the installed CLI is `f6b0050689`, not an ancestor of the pin, 85 files differ; Core's pack pin `a79c36318` is 50 commits behind open-packs HEAD; the 231 baseline; zero outer imports of `charter.offering.api`; six `builtin:` guard ids; the styleguide scope enum.

## C: faithfulness

The only mismatches are those in findings 2, 6, 9, 14, 17 and 18. The other sampled statements match their cited report sections.
