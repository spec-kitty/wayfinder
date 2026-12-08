---
title: "Operation Crime Scene: First Light claims checked against charter"
description: Working file of the charter stream, round 2 - five claims of the First Light delivery mapping checked in charter's code, schemas, ADRs and scenarios.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 37
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** A round-2 working file of the charter research stream: First Light claims checked against charter. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `work/r2-firstlight-verification.md` (sha256 `6b7207ff6958` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.

# R2: verification of "Operation First Light delivery mapping v2" claims (L3, L7, L9, L6, overrides)

Repo: `/home/user/spec-kitty-charter` at `174a07290` (read only). Open packs: read-only clone at
`/home/user/crime-scene-charter/work/open-packs` HEAD `88c38e6`, read with `git show`/`git grep` on `HEAD`.
No Gradle run was needed: every verdict below rests on code, contract schemas, ADRs and scenarios read
statically. `cs2-copy` was not touched (status clean). Side effect to note: one `git grep` in the open-packs clone
triggered git's background auto-gc (object repack only, no ref or content change); later calls used `-c gc.auto=0`.

Note: the repo already contains an in-tree reconnaissance that makes most of the same claims
(`docs/plans/engineering-notes/first-light-reconnaissance-2026-12-07/a2-graph-walkers-and-relationships.md`, rows D1 to D8).
It was used only as a map; every line cited below was read in source.

Legend for "stated?": **G** = stated guarantee, **NG** = stated non-guarantee / deliberate decision, **U** = unstated.

---

## L3. "Edge reasons are dropped from the effective graph, so a reuse caveat is lost (0 of 31 edges keep a reason)"

Verdict: **REFINED** (the drop is real but deliberate and contract-stated for the graph; reasons survive on other reads).

Evidence:
- Packs do carry a reason on edges. Open packs: `packs/architecture/drg/fragment.yaml:152-210` (e.g. `reason:` on
  `instantiates`, `scope` and `suggests` edges); 504 `reason:` lines across `packs/*/drg/fragment.yaml`
  (1,061 edges in all). The service reads it: `ClosureViewSession.java:564` builds `MergedSnapshot.Edge(..., edge.when(), edge.rationale())`;
  `MergedSnapshot.java:75-80` holds `when` and `rationale`.
- The graph drops it by construction: `service/packs/.../application/GraphProjection.java:153-156` maps every
  non-tension link to `new Edge(source, relation, target)` (the wordless constructor), and the record's compact
  constructor `GraphProjection.java:81-84` throws `IllegalArgumentException("only a tension edge carries words ...")`.
  Wire mapping `service/activations/.../infra/api/EffectiveReadMapper.java:226-241` writes `when`/`reason` only for `TENSION`.
- **This is a stated decision, not an accident**: ADR-0045 decision 9 (`docs/adr/0045-...md:181-189`): "No other
  relation's edge carries them; the schema says so with a documented `oneOf`. *Open review item:* the words are added for
  tension edges only." The contract enforces it: `contracts/charter/schemas/EffectiveGraphEdge.yaml:1-30`
  (description "No other edge carries when, reason or reconciledBy"; `if/then/else` whose `else` forbids `when`/`reason`).
- Reasons are NOT lost everywhere:
  - effective artifact list and action context carry `suggestion.{when,reason}` for an artifact reached only through
    `suggests` and `not_selected`: `EffectiveSet.java:369-385` (`suggestionsOf`), `EffectiveReadMapper.java:421-426`,
    schema `EffectiveArtifactSuggestion.yaml`; stated by ADR-0059 #408 ruling 3 (`0059...md:371-375`).
  - the profile governance reads keep words for every relation (`GovernanceEdgeWords`; scenario
    `agent-profile-reads.feature:250`, `effective-agent-profile.feature:263`).
  - the action context keeps words for `suggests` entries only: `ActionContextWalk.java:507-512` (`suggestsOnly`, rule E12).
- So a reuse caveat on a `requires`/`scope`/`refines`/`rejects` edge is invisible on the graph, references and context reads;
  a caveat on a `suggests` edge survives only while its target stays `not_selected` (see L7: a cascade erases it).
- "0 of 31 edges": the count is **UNVERIFIABLE** here (it is a run observation), but it is structurally guaranteed:
  no non-tension graph edge can carry a reason.

Tests that pin it:
- Unit: `GraphProjectionTest.java:241-265` asserts the constructor refuses words on a `REQUIRES` edge.
- Scenario: `tensions.feature:148-160` (Case 5) asserts a `requires` edge "has no tension words", but its fixture edge
  (`service/packs/src/testFixtures/resources/example-packs/tensions/drg/fragment.yaml:76-78`) has no reason, so no
  scenario proves an *authored* reason is dropped at the wire. The schema `else` branch is the effective pin (any contract
  validation of the response would fail on a reason).
- Context: `effective-graph-and-context.feature:443-580` (US5 AS4) authors `reason: R2 is the safe path` on a
  suggests edge whose target is also `requires`-reached and asserts R2 is a plain entry, i.e. the reason is not shown.

Stated?: graph drop **NG** (ADR-0045 d9 + schema), flagged as an open review item. References and context drops for
hard relations: **U** (no ruling covers them; only rule E12 for context).

---

## L7. "Cascade stores targets as `selected` (suggestion becomes binding, indistinguishable, Q1). Unmet `requires` is silent. No pre-adoption state."

### 7a. Cascade stores `suggests` targets as `selected`, no provenance: **CORROBORATED**
- `CascadeRules.java:64-70`: `CASCADE_RELATIONS` includes `SUGGESTS`. `CascadeRules.java:152-163` (`applySelect`)
  adds every in-scope reached artifact to `selecting`, then `withSelections` (`:427-433`) calls `withSelected` on each.
  No via/provenance field exists in `ActivationDocument` or the contract.
- The read reason enum (`EffectiveArtifactReason.yaml`) has no "cascaded" value: a cascaded suggestion reads `active/selected`
  exactly like a deliberate choice. The suggestion marker is computed only for `not_selected` targets
  (`EffectiveSet.java:374-383`, `notSelected(...)`), so once cascaded the edge's `when`/`reason` vanish from the read.
- Write answer `ActivationChange.applied` (`ActivationChange.yaml:26-38`) lists ids without a route.
- **Stated non-guarantee**: `contracts/charter/schemas/ActivationConfig.yaml:28-29` "Not in the document, by ruling
  (2026-10-31): per-entry provenance ..."; scenario `effective-reads.feature:1784-1788` (A13): "Prior selections are not
  remembered". That the cascade selects `suggests` targets is stated: ADR-0059 D2.1 (`0059...md:105`), #408 ruling 1
  (`:346-356`, "An artifact reached over requires is selected at any depth"), `logical-model.md:402` ("Soft
  recommendation. Cascade activation also follows it.").
- Scenarios: `activation-cascade-depth.feature:164-184` (suggests chain lands in `applied`), `:186-276` (depth bounds),
  `:381` (round trip not exact). Opt-out: `depth: 0` or no `cascade` (`SelectionRequest.yaml:7-12`, absent = no cascade).
- What is **U**: that "soft becomes binding" is the consequence (no doc says a cascaded suggestion is binding or warns of it).

### 7b. Unmet `requires` is silent: **REFINED** (silent at read; reported once at write in one case)
- Read: `InForceResolution` reads only `overrides`, `enhances` and mission-type bindings (never `requires`), and
  `requiredNotInForce` (`InForceResolution.java:399-408`) covers floor artifacts (required/locked by policy) only.
  `EffectiveSet.java:374-383`: a hard-reached target gets no marker. No skipped-report bucket for an unmet edge.
- Write: no refusal. `DocumentRules.java:385-409` refuses a deny on a pack-floor artifact (`requiringPacks`), not on a
  `requires` edge target. One partial signal: a cascading select that hits a denied `requires` target reports it in the
  write's `skipped.skippedDeactivated` with `viaRequires: true` (`CascadeRules.java:364-372`); at read that field is
  always `false` (ADR-0059 `:543-544`, DIV-228/229). Not persisted.
- Scenario pinning the silence (partially): `effective-graph-and-context.feature:42-114` (D requires R, R not selected:
  D is a node, the edge is gone, nothing else asserted); `effective-reads.feature:376-379` ("Nothing is pulled in", enhances).
- Stated?: "no read-time pull" **NG** (ADR-0059 A4, `0059...md:108-110,115`). The absence of any diagnostic is **U**
  (contrast `logical-model.md:401` "Hard dependency", which a reader could take as enforced).

### 7c. "There is no pre-adoption state": **REFINED**
- Stored: true, the document has `selected` and `deactivated` only (`ActivationConfig.yaml`), no proposed/suggested list.
- Read: false as worded. Without a cascade, a `suggests` target of an in-force artifact is listed `inactive/not_selected`
  with `suggestion {when, reason}`: a derived pre-adoption state. **G**: #408 ruling 3 (ADR-0059 `:371-375`),
  `EffectiveArtifactSuggestion.yaml`, scenario `effective-reads.feature:1712-1783`. It disappears once a cascade selects the
  target (7a), and it is not stored, so it cannot be acknowledged or declined except by deny.

---

## L9. "Pin is a version label, not honoured (ADR-0085 d2, justified gap)"

Verdict: **CORROBORATED, with a refinement** on what "stored, read, ignored" means.
- Stored: `PackPin.version` in the document (`PackPin.yaml:19-27`).
- Validated: on create only, a pin not equal to the held version is `422 version_not_held` (`DocumentRules.java:265-280`);
  other writes run with `tolerance.pinsDropped()` and drop it into `droppedPins` (`ActivationWrites.java:52, 385`;
  `ActivationChangeMapper.java:58`).
- Read: reported in `pinNotHeld` (`EffectiveSet.java:418-424`).
- Ignored at resolution: `InForceRequest.java:22-24` "The resolution carries them and never consults them"; the only
  consumer is `ClosureViewSession.java:504` passing `query.pins()` through. Composition uses the single held version.
  The same javadoc says "a pin decides which packs compose, upstream of the merged closure", which no code does
  (`ClosureRoleFacts` "pins" are unrelated role pins). A pin that equals the held version is trivially satisfied; after a
  forward replace the activation is governed by the new content.
- Stated?: **NG**, explicitly. ADR-0085 d2 (`0085...md`, Decision 2): "**The service as built does not yet honor this.**"
  plus Risks "A pin is relied on before it is honored"; `docs/plans/first-light.md:75-79` "recorded as the service has it,
  not as intended". Intent (**G**, unbuilt): ADR-0085 d2 / ADR-0033 d7.
- Tests: `activation-register.feature:527` (dropped by PUT, refused by POST), `activation-ruling-changes.feature:235` (B1),
  `effective-reads.feature:1525` (pinNotHeld; a held pin is not listed). Assertions of an honoured pin exist only as
  `@WIP` (excluded) in `journeys/journey-09-upgrade-packs.feature:42-56`.
- **Docs that read as claiming the pin works (contradicting ADR-0085 d7's landing list)**:
  - `contracts/charter/schemas/PackPin.yaml:23-25`: "The pack version the activation builds on ... with several
    versions held side by side, the newest (ADR-0033 D7)". Cites only ADR-0033; ADR-0085 d7 required adding ADR-0085.
    `contracts/offering/schemas/ActivationConfig.schema.json` has 0 mentions of 0085.
  - `journey-09-upgrade-packs.feature:4-6` still says "The project opts in by updating its active charter"; ADR-0085 d7
    required rewording it to "live by default and pinned by choice". Last touched 2026-11-12 (`7ab2531fb`), before the
    ADR's acceptance on 2026-12-05. These are unfulfilled consequences of an accepted ADR.

---

## L6 (partial). "`when` is prose; `scope` and `explicitAllowances` unused in resolution; enforcement is three fixed values"

Verdict: **CORROBORATED**.
- `when`: a free string (`EffectiveArtifactSuggestion.yaml` "so the agent decides when it applies"); no code evaluates it.
  **NG** (stated as agent-judged).
- `explicitAllowances`: only in `packs` storage/API (`DirectiveYaml.java:36,50`, `DirectiveBinding.java:47,62`,
  `DirectiveController.java:65-131`, `ArtifactDtos.java:163`); zero hits in `service/activations` or `InForceResolution`.
- Directive `scope` (string field, `Directive.yaml:48-53`): no read in activations or resolution (the only `.scope()` hit,
  `ActivationWrites.java:213`, is the cascade scope parameter).
- Enforcement: `Enforcement.java` enum `REQUIRED`, `LENIENT_ADHERENCE`, `ADVISORY`; used only by `Directive.java`,
  `DirectiveBinding`, `DirectiveController`. Not consulted by the floor or resolution (the floor comes from policies/presets),
  so `enforcement: required` on a directive does not make it required in force.
- Stated?: **U** for all three as resolution semantics (schemas describe them as served fields only).

---

## "Overrides on main unresolved (review P4)"

Verdict: **CONTRADICTED** as "unresolved" (resolved in code and scenarios), **REFINED** on what "satisfy" means.
- Hides target: `InForceResolution.java:146-163` (`classify`: an overrider in `held` hides an `open` target; non-open →
  `overrideNotApplied`), transitive hiding with `override_cycle` refusal. Reason `overridden` only when the target is
  selected (`EffectiveArtifactReason.yaml` description).
- Satisfies the floor: `DocumentRules.java:396-409` (`unsatisfied(...)` asks the in-force resolution; an active override
  satisfies a required, not locked, artifact). **G**: ADR-0059 amendment 2026-11-09 D4 and R11 (`0059...md:410-441`).
- It does **not** satisfy a `requires` edge in any checked sense, because `requires` is never checked at read (L7b);
  the cascade does not follow `overrides` (ADR-0059 D2.5, `0059...md:160`).
- Scenarios: `effective-reads.feature:443` (US3 AS6 hides with `overridden`), `:518` (chain), `:602` (required T
  satisfied by override), `:854` (locked not applied), `:3203` (B6/B7 warning); `activation-deny-satisfied.feature:134-325`
  (IC-13 write side); `effective-overriders.feature:146-265`; `effective-graph-and-context.feature:116-215` (layer overrides).
- The "main unresolved" observation (`consumer-evidence.md:84`, `consumer-evidence-details.md:315`) came from main runs
  that never selected an overrider; the in-tree a2 row D6 re-probed both builds and found identical behaviour. An applied
  `overrides` edge can never appear in the graph (target out of force, `GraphProjection.java:154`); that invisibility is **U**.

---

## Stated vs unstated: tally for this sample

| Item | Behaviour | Stated? |
|---|---|---|
| L3 graph drops edge reasons | real | NG (ADR-0045 d9, schema), open review item |
| L3 references/context drop for hard edges | real | U |
| L7a suggests cascades into `selected`, no provenance | real | NG (ActivationConfig ruling 2026-10-31; A13 scenario) |
| L7a "soft becomes binding" consequence | real | U |
| L7b no read-time pull for `requires` | real | NG (ADR-0059 A4) |
| L7b no diagnostic for unmet `requires` | real | U |
| L7c pre-adoption state | exists at read (suggestion marker) | G (#408 ruling 3); storage-level absence U |
| L9 pin not honoured | real | NG (ADR-0085 d2), but PackPin.yaml and journey-09 still read as G |
| L6 when/scope/explicitAllowances/enforcement unused | real | when NG; rest U |
| overrides hide + satisfy floor | works on main | G (ADR-0059 R6/R11) |

On this sample the claim "most broken guarantees were never stated" does **not** hold as worded: the core behaviours
(graph reason drop, cascade without provenance, no read-time `requires` pull, pin gap) are each a **stated
non-guarantee or deliberate decision**. What is unstated is the **consequence and the absence of diagnostics** (soft
becomes binding, unmet `requires` invisible, override invisible in the graph, reasons lost on hard edges outside the
graph, enforcement/scope/allowances inert). The one real "stated guarantee vs behaviour" gap is documentation drift:
`PackPin.yaml` and `journey-09` still describe a working pin / opt-in, contrary to ADR-0085 d7's own landing list.
