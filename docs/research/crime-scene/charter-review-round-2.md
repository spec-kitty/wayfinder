---
title: "Operation Crime Scene: independent review of the charter addendum"
description: The independent reviewer's report on the charter round-2 addendum.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 38
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The independent review of the charter round-2 addendum. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `work/r2-review.md` (sha256 `d99f22c0bac9` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.

# R2 review: independent adversarial review of `addendum.md`

**Read-only, 2026-12-08.** Reviewer: an independent subagent, not the addendum's author. Charter HEAD `174a07290`;
open-packs clone at `88c38e6`. No repository or GitHub writes; `gh api` was used read-only.

Verdict scale: **stands**, **stands with correction**, **overstated**, **contradicted**.

---

## 1. N-1 and the I-01 reclassification (DIRECTIVE_029)

### 1a. Factual base

> "`implement.step-contract.yaml:49-54` and seven `documentation-*` contracts delegate `commit` to DIRECTIVE_029
> (`enforcement: required`: avoid signing agent commits). Charter's `selected_directives` omits 029."

**Verdict: stands with correction.**

- `implement.step-contract.yaml:49-56`: step `commit`, "Commit changes with co-author attribution", `delegates_to:
  {kind: directive, candidates: [DIRECTIVE_029, DIRECTIVE_033]}`. Confirmed.
- **The count is wrong.** 15 of the 18 files in `.kittify/missions/built_in_step_contracts/` list 029. That is
  `implement` plus 7 `documentation-*`, 5 `research-*`, `plan` and `specify`, not "seven documentation-* contracts".
  `software-dev/actions/implement/index.yaml:8` also lists `029-agent-commit-signing-policy`.
- 029 at `88c38e6`: `enforcement: required`. The intent is "Agent-authored commits must avoid GPG or SSH signing **in
  unattended workflows** so automation does not fail on missing key material or unverifiable signatures". The scope is
  "LLM or automation-authored git commits created during implementation, review remediation, or release preparation".
  Both validation criteria are quoted correctly. Confirmed.
- `charter.yaml:25-37`: `selected_directives` omits 029. Also `governance.commits: {}`, so charter has no commit
  policy at all. Confirmed.
- **Provenance omitted.** The built-in step contracts were last touched by `0beb0a87b` (2026-10-13, "initialize the
  repository as a Spec Kitty project"). They are core's scaffolding, installed at init and never edited. Under
  charter's own model, `delegates_to` is retired (ADR-0077 d6, per `consumer-evidence-details.md:857`). A delegation
  is a set of *candidates*, linked only "when the closure holds it" (`service-contract.md:84`). Calling them "charter's
  built-in step contracts" overstates charter's ownership.

### 1b. Did 029 reach the sessions that did the signing rework?

> "029 is not selected, yet it reaches charter's mission work"; "Session context is unseen, so whether sessions ever
> saw 029 is unknown."

**Verdict: overstated, and partly answerable from the repository.** The addendum calls exposure "unknown". It is not
fully unknown, and the evidence points away from exposure.

- `kitty-ops/` holds 152 Op records. Only 3 mention DIRECTIVE_029: `01M6F88C…`, `01M6F88W…` (2026-11-02) and
  `01M6G4JD…` (2026-11-03). All 3 are `actor: "opencode"`, and all 3 say
  **"Unresolved delegation candidates: DIRECTIVE_029, DIRECTIVE_033"**. The runtime itself reports 029 as *not
  resolved* under charter's governance, so only the bare id was surfaced, never its text.
- Claude sessions recorded step-contract Ops only on 10-18, 10-26 and 10-27. None of those Ops names 029. No
  step-contract Op is recorded after 11-03.
- The signing rework PRs were opened between 11-09 (#427, #460) and 11-20 (#616), when no step-contract Op exists.
- `git log --all` contains no commit message that mentions DIRECTIVE_029 or "signing policy". Outside `.kittify`,
  `kitty-ops` and a migration patch, 029 appears in no kitty-spec.

**Repository evidence for the actual 029 linkage, which the addendum missed.** It runs through the spec-kitty CLI,
not through step-contract text:

- `DM-01M6XSRSK0N9PEVJ7EHM45475V` (layer-merge mission, 11-08) says: "The CLI commits the analysis report unsigned
  (commit.gpgsign=false) and binds a receipt to that commit's SHA; implement refuses … once the commit is re-signed."
  Also: "Every commit the runner authors stays signed."
- `DM-01M6XY0SVNASDDCNTJ3DPJP3Q6` says CLI status commits "cannot be re-signed without invalidating the recorded
  head".
- So the CLI's automation behaves as 029 asks: its own commits are unsigned. The sessions' signing posture collided
  with that behaviour mechanically. That collision is part of what made the re-sign rework costly.
- Whether the CLI does this *because of* 029 cannot be shown from this repository, since core's code is not here.
  The behaviour matches 029 either way.
- Both decision moments were resolved by `claude-runner` 2 to 13 seconds after they were opened. They are not operator
  rulings. The operator-side source is the WP-prompt text "sign them if signing works" (for example `slice-a2-…/tasks/
  WP01-…md:179`), which is *conditional*. That is compatible with 029's rationale: do not fail on missing key
  material.

### 1c. Does 029's scope cover these cloud sessions?

**Verdict: contested, and the addendum does not engage with it.**

- 029's own scope sentence covers any LLM-authored commit during implementation. Its intent and rationale are limited
  to *unattended* workflows, and to the failure mode "missing key material or unverifiable signatures".
- The sessions ran with signing configured (round 1: "Env git config forced signing"). An operator dispatched and
  monitored them. Their rationale for signing was provenance, not portability.
- Charter's own First Light reconnaissance, committed in the HEAD window
  (`docs/plans/engineering-notes/first-light-reconnaissance-2026-12-07/consumer-evidence-details.md:312`), already
  judged this: "**QUALIFIED** … 029 is scoped to unattended automation, so it is a partial, not general,
  contradiction". `consumer-evidence.md:120` adds: "DIRECTIVE_029's scope (unattended automation) is in prose, so it
  reads as universal".
- The addendum relies on First Light elsewhere but does not cite this qualifying judgement, which bears directly on
  N-1.

### 1d. Classification

> I-01 now "**Governance conflict + disproportionate enforcement** (conduct against a `required` directive) … **U3
> raised in priority**"; "The signing rework ran opposite to it".

**Verdict: overstated.**

- "Conduct against a `required` directive" assumes that 029 was in force for charter and that it covered these
  sessions. Neither holds on the evidence:
  - 029 is unselected, and the runtime reports it as unresolved.
  - Its scope is contested (1c).
  - No session is shown to have seen its text (1b).
- The defensible finding is a **latent doctrine conflict**:
  - core scaffolding names a `required` directive, scoped by prose to unattended automation;
  - charter neither selects nor deselects it, and its `commits` policy is empty;
  - the CLI's unsigned-commit behaviour, consistent with 029, collided mechanically with the session signing posture.
- That keeps I-01's round-1 classification (proxy-induced → vestigial) and adds a contributing cause, "tooling that
  implements an unselected doctrine". It does not justify a reclassification to "governance conflict".

**Corrections.**

- N-1 title: "A `required` directive charter never selected is named, unresolved, by core's built-in step contracts,
  and the CLI's matching unsigned-commit behaviour collided with the sessions' signing posture."
- Evidence level: E3 for the linkage (files, three Ops, two decision moments). For "conduct ran against it", **E1**:
  no exposure shown, and scope contested.
- I-01: keep round 1's classification and add "contributing cause: CLI automation unsigned (consistent with 029) vs
  session signing". Remove "U3 raised in priority" unless the operator confirms that 029 was meant to bind.
- Replace the "competing explanation: the operator knowingly overrode 029" with the better-supported one: 029 was
  never surfaced to the Claude sessions beyond an unresolved id, and its unattended-automation rationale did not apply
  to a configured-signing, operator-monitored session. Speculating about what the operator knew is motive attribution
  without evidence (see 5).
- §d item 1 ("Who wins…") should say that the repository leans to "029 was invisible", per 1b.
- I-02 ("one cause added": the `commit` step's title "co-author attribution"): the same exposure caveat applies. That
  title also reached no Claude session after 10-27, so it is a *possible* source, E1. It should not be counted as one
  of "three sources, never reconciled".

---

## 2. N-2 (PackPin wording vs `InForceRequest` and ADR-0085)

> "`PackPin.yaml:23-25` ('The pack version the activation builds on') … vs `InForceRequest.java:22-24` (never
> consulted) and ADR-0085 d2 (gap stated). ADR-0085 d7 required these texts to be updated on landing; they were not."

**Verdict: stands in substance; the attribution of what d7 required is inaccurate.**

- `InForceRequest.java:21-23` (javadoc `@param pins`): "The resolution carries them and never consults them: a pin
  decides which packs compose, upstream of the merged closure". The only consumer is `ClosureViewSession.java:504`,
  which passes the pins through. Confirmed.
- ADR-0085 d2 says "**The service as built does not yet honor this**", and Risks says "A pin is relied on before it
  is honored". The gap is stated.
- What d7 requires on acceptance (`0085…md:151-161`):
  - journey-09's opening description is to be *reworded* to "live by default and pinned by choice";
  - the `ActivationConfig.schema.json` and `PackPin.yaml` descriptions are to "**add this record**", that is, cite
    ADR-0085. Nothing requires their wording to be changed.
  - also: docs and glossary per the reconciliation; First Light wording; an ADR-0033 note.
- "The pack version the activation builds on" matches ADR-0085 d2's *intended* semantics, which ADR-0085 keeps. It is
  a contract text describing the canonical model, which charter's "model is canonical" rule allows ahead of the
  service. The actionable drift is therefore:
  1. journey-09 still says "The project opts in by updating its active charter" (`journey-09-upgrade-packs.feature`,
     lines 4-6). That directly contradicts ADR-0085 d1 and is explicitly listed in d7.
  2. `PackPin.yaml` (lines 2, 26) and `ActivationConfig.schema.json` (lines 189, 208) cite only ADR-0033 D6/D7, a
     decision that is now superseded in part, and not ADR-0085.
- **Does ADR-0085 permit a later update? No.** d7 says "On acceptance, the landing pull request also changes these".
  The acceptance landing was PR #697 (`80f820fa4`, 12-05). It touched 6 files, none of them on the d7 list. Its "Not
  done" section names only the 12-03 changelog and the First Light pages, so the omission is **undisclosed**. No open
  PR or issue mentions 0085; the only open PR is #695.
- **Urgency U2: stands.** Not U0 or U1: no released behaviour changed, the gap is stated in the ADR and reported at
  runtime (`pinNotHeld`), and the honoured-pin scenarios are `@WIP`. Not U3: this is not a semantics question, and the
  required text is already decided by d7.
- **Evidence level: raise from E2 to E3.** That the obligation is unmet is directly observable (an ADR checklist, the
  landing diff, the PR body). "E2 (purpose mismatch)" undersells it.
- The javadoc point ("which no code does") is fair but minor. One upstream use exists: the create-time
  `version_not_held` refusal (`DocumentRules.java:265-280`).

**Correction.** Reword N-2 to: "ADR-0085 d7's landing checklist was not carried out, and PR #697's 'Not done' does not
disclose it. journey-09 still describes opt-in upgrades, contrary to d1. `PackPin.yaml` and the canonical JSON schema
still cite only the superseded ADR-0033 D7." Drop the implication that "builds on" is itself false. Evidence E3, U2.
Apply the same fix to the L9 row in §a ("neither was done" → "d7's list was not done; PackPin's required change is a
citation").

---

## 3. Restatement: 16 tactics and the "three strengths" as drift

### 3a. "16 `how-we-apply-*` tactics, one per selected directive … They narrow or adapt shared directives by restating them."

**Verdict: stands with correction.**

- There are 16 tactics in `.kittify/charter/generated/tactics/`, but `selected_directives` has **12** entries.
- The 16 match the 16 catalog directive references in `charter.yaml`. Four of them apply charter's **own** directives
  (`PROJECT_001`, `PROJECT_002`, `QA_003`, `NO_FULL_HEAVY_SUITES_IN_MISSION`), not shared ones.
- Corrected wording: "16 tactics, one per directive in charter's catalog: 12 apply selected directives (10 shared
  `DIRECTIVE_0xx`, plus RECONCILE… and USE_C4…), 4 apply charter's own project directives."
- The DIRECTIVE_032 example stands (`how-we-apply-directive-032.tactic.yaml`, lines 9-11).

### 3b. "The three coexisting strengths of the fold rule … are all copies that diverged."

**Verdict: contradicted for the fold rule; stands for the review-policy "dropped".**

- **One commit, one author, three files.** `24121492d` (2026-11-22 09:15 +0100, "nits and minors are folded when we
  can") changed `charter.md`, `AGENTS.md` and `issue-tracker.md` together.
  - In that single commit the author chose a softer heading in `charter.md` ("**Nits and minors are addressed when we
    can**") over a firm rule body ("folded … before it merges").
  - Rule 1 got a firm list with three allowed reasons for not folding.
- **Harmonised next morning.** `9f1412a0e` (11-23, "the fold rule wraps at the page width, names nits in Rule 1")
  again edited all three files together. At HEAD, the three copies agree: fold below MEDIUM before merge, otherwise
  "Not done" with a reason.
  - "When we can" now survives only inside the quoted operator rationale, in all three files.
  - The difference between "before merge unless 3 reasons" (Rule 1) and "record a concrete reason" (AGENTS.md,
    charter.md) is a summary that leaves out detail, not a change in strength.
- **"Fold every finding" is a different rule.** It comes from `8adcd4ffa` (11-25, "reviews run in the runner's session
  with subagents; no reviewer sessions"). That commit also wrote all three of its copies at once (charter.md,
  AGENTS.md, `cloud-session-setup.md`).
  - Its subject is *who reviews*, not the fold disposition.
  - Its "every finding" is broader than "below MEDIUM", but it was introduced deliberately by a later ruling, not by
    copies drifting.
- So the "three strengths" are (i) an operator's quoted rationale, (ii) the codified rule, and (iii) a later
  orchestration ruling with broader wording. That is a **specification-layering or wording-choice** issue by one author
  in two commits, not restatement drift. Restating the rule in three places did not *produce* the divergence.
- **Genuine drift does exist elsewhere.**
  `generated/tactics/review-policy-tactic.tactic.yaml:15` still lists "dropped" as a disposition. It was last touched
  `30eff3b06` (10-19) and not regenerated when `24121492d` removed "drop". That is a true copy that diverged.
  - The `verifyAll` claim in four texts was not re-verified here.

**Corrections.**

- In the L5 row and the restatement bullets, remove the fold-rule strengths from the "copies that diverged" examples.
- Restate the fold-rule finding as: "two operator rulings three days apart (11-22 fold below MEDIUM; 11-25 the runner
  folds every finding) overlap, and their scopes are not reconciled. Each was written to all its copies in one commit."
- Keep the review-policy "dropped" as the restatement-drift example.
- §b "Doctrine drift … The drift has one mechanism: restated copies" → "one *contributing* mechanism". The fold case
  shows that unreconciled successive rulings are a second mechanism that a single home alone would not prevent.

---

## 4. ADR-0023 and #579

> "The gate's silent-skip risk was **stated in advance**: ADR-0023 'Risks', 10-22 … #579 (11-14) broke that stated
> mitigation: a SIGPIPE skip is not a detection error."

**Verdict: the first half stands. "Broke" and the date are wrong.**

- `git log -L111,112` on `docs/adr/0023-ci-gate-required-check.md` names only `6294134ba` (2026-10-22). The risk text
  is unchanged since then. Stated in advance: **stands**.
- **#579 is dated 2026-11-15** (created 12:08 UTC; closed 11-17; fix `3b384302d`), not 11-14.
- **#579 broke nothing.** The defective `printf | grep -Eq` under `set -euo pipefail` is in the gate's first commit,
  `186243765` (2026-10-22), on the same day as the ADR. The mitigation "failing closed on a detection error" never
  covered this failure mode. #579 *found* a latent defect present since the gate existed. "Broke" implies a regression
  that did not happen.
- The addendum's own G1 row already uses the right frame: "a stated mitigation that did not cover its failure mode".
  The two passages are inconsistent.

**Correction.** "#579 (filed 11-15) showed that the stated mitigation never covered a SIGPIPE misclassification. The
defect was in the detector from its first commit (`186243765`, 10-22), so the guarantee was stated with a gap from day
one." This *strengthens* the contradiction of "never written down" (it was written down) and changes the lesson from
"breakage" to "a mitigation that was never tested against its failure modes".

---

## 5. Motive attribution, evidence levels, prevalence, recommendations

| # | Claim | Verdict | Correction |
|---|---|---|---|
| 5.1 | "Competing explanation: the operator knowingly overrode 029." (§b I-01) | **Motive attribution without evidence**, and not the most plausible alternative | Replace with "029 was never surfaced beyond an unresolved id; its rationale did not apply" (1d). |
| 5.2 | "under an operator ruling in briefs" (§b I-01) | **Partly unsupported** | The signing decision moments in kitty-specs were resolved by `claude-runner` in seconds. The brief text seen says "sign them if signing works" (conditional). Say "a brief instruction (conditional, as seen) and runner decisions". |
| 5.3 | "conduct ran against it" (N-1), "ran opposite to it" (I-01) | **Overstated, E1** | See 1d. |
| 5.4 | "Validation criteria **such as** DIRECTIVE_029's … accept the presence of a statement" (restatement bullets) | **Unsupported prevalence** in the bullets. N-3 itself correctly says prevalence was not measured | Write "DIRECTIVE_029's validation criteria (one directive read; prevalence not measured) …" in the bullets too. |
| 5.5 | "**This is round 1's H5 deviation-authority gap in a concrete case with real cost**" | **Overstated** | The cost (I-01 rework) is real. Its link to 029 is E1. Say "a *possible* case". |
| 5.6 | H5 "E2–E3 → E3/E4 … One material case: the I-01 conflict" | **Partly overstated** | The L6/L7a model evidence supports E3. The I-01 case no longer qualifies as "material". Keep E3, without "/E4". |
| 5.7 | Doctrine drift "U3 for the mechanism … A single home with references is the structural option" | Stands as a stated option | Add that a single home would *not* have prevented the 11-22/11-25 overlap (3b). |
| 5.8 | §(a) Cartography: "Charter's 11-10..13 re-authoring … is the same shape" | Stands as a parallel. It is labelled unverifiable for Wayfinder | None. |
| 5.9 | Any recommendation that weakens a guarantee | **None found.** The addendum recommends no design. G1, G7 and G9 are refinements. "U2 if the operator wants the current signing posture recorded against 029" would *record* a deviation, not remove a control | None. Note for the record: a response to N-1 must not simply deselect or override 029 globally. The CLI's unsigned automation relies on it, and the right fix is to scope 029 (attended vs unattended), not to drop it. |
| 5.10 | "Only I spot-checked three citations" (Method) | Stands. I re-checked `GraphProjection.java:81-84`, `CascadeRules.java:64-70` and `ClosureViewSession.java:564`, and they match | None. |

---

## Summary of material corrections

1. **N-1 / I-01:**
   - The contract count is wrong: 15 of 18 step contracts name 029, not 8.
   - "Conduct ran against a required directive" is E1. The repository shows 029 surfaced only as an "Unresolved
     delegation candidate" id in 3 opencode Ops on 11-02/03, never to the Claude sessions that did the rework
     (11-09..20).
   - 029's scope is contested ("unattended"), and First Light already rated it QUALIFIED.
   - The real linkage is the CLI's unsigned commits colliding with session signing (decision moments `DM-01M6XSRS…` and
     `DM-01M6XY0S…`, both runner-resolved).
   - Revert I-01 to round 1's classification plus that contributing cause. Drop "U3 raised in priority" and the "operator
     knowingly overrode" motive.
2. **N-2:**
   - Stands, but restate it: d7 required a *citation* in PackPin and a *rewording* of journey-09. Neither was done.
   - PR #697 did not disclose the omission.
   - Raise the evidence level to E3 and keep U2.
3. **Restatement:**
   - 16 tactics, but 12 selected directives, and 4 of the tactics apply charter's own project directives.
   - The fold rule's three copies were written in one commit (`24121492d`) and harmonised in one more (`9f1412a0e`).
     "Fold every finding" is a separate 11-25 ruling (`8adcd4ffa`).
   - That is unreconciled successive rulings, not copy drift. The review-policy "dropped" is the genuine drift example.
4. **ADR-0023 / #579:** "broke" is wrong. The detector had the SIGPIPE defect from its first commit (`186243765`,
   10-22), so the mitigation never covered it. #579 is dated 11-15, not 11-14.
5. **Prevalence:** "validation criteria such as 029's" generalises from one directive. Mark it unmeasured in the
   restatement bullets as well.
