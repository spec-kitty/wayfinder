---
title: "R4: Resolution integrity and reproducibility"
description: Historical research report on revision identity, provenance, reproducibility and what happens when packs or activation change during ongoing work.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 5
  label: "R4 Resolution integrity"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R4 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R4: Resolution integrity and reproducibility

Researcher R4, Operation Rosetta. Read-only reconnaissance. Evidence, not architecture.

Short repo names used below: `charter` = spec-kitty-charter@acb4b140b, `open-packs` = spec-kitty-open-packs@f608be11b,
`core` = spec-kitty@5b8f2318c, `events` = spec-kitty-events@1774473df, `wayfinder` = wayfinder@0c1b32965,
`composer` = spec-kitty-pack-composer@d40a8bac2. "Doctrine" and "DRG" appear only where the code or a document still
uses them; they are legacy names.

## 1. Scope and revisions inspected

Read in full or in the cited parts:

- **charter docs:** `docs/architecture/resolution-model.md`, `events-and-ledger.md`, `service-lifecycle.md`;
  `offering-and-activation.md` (sections "Tags", "Either-tag If-Match"); `composition-and-activation-rules.md`
  (rules W11, W12, E1); `docs/context/conceptual-model.md` ("The active charter over time");
  `docs/context/user-journeys/09-upgrade-packs.md`; `docs/plans/open-questions.md` (rows 9, 10);
  `docs/glossary/charter/README.md` (Activation Context, Active Charter entries).
- **charter ADRs:** 0005 (decisions 2 to 9), 0011 (whole), 0033 (whole), 0065 (status, D9), 0081 (decision 2, consequences).
  Status lines only for 0012, 0013, 0015, 0018, 0020, 0034, 0036, 0042, 0046, 0048, 0053, 0055, 0059, 0063, 0083.
- **charter contract** (`contracts/charter`, `openapi.yaml` `info.version: 0.2.0-SNAPSHOT`): schemas `Activation`,
  `ActivationConfig`, `PackPin`, `ServiceInfo`, `PackSource`, `PackSourceRecord`, `Sha256Digest`,
  `EffectiveActionContext` (head), `PackRegistration` (version, revision), `OfferingPack`, `ActivationPackList`;
  every file in `headers/`.
- **charter service code:** only two greps (`charter-closure/v1` in `ClosureQueries.java`; `pinNotHeld` in the
  activations module). No Java was read line by line.
- **open-packs:** `packs/*.source.yaml` (built-in, internal, writing), `packs/built-in/pack.yaml` and
  `pack-manifest.yaml`, `packs/foundation/pack.yaml` and `pack-manifest.yaml` (head), `charter.lock.yaml`.
- **core:** `packs/built-in.source.yaml`; `src/charter/offering/packs/pack_pin.py` (head), `pack_descriptor.py` and
  `pack_manifest.py` (symbol list); `src/charter/hasher.py`; `src/charter/activation/context_json.py:95-135`,
  `schemas.py:340-360`, `context_state.py` (head), `activation_ledger.py` (head);
  `src/specify_cli/invocation/record.py:45-65`, `executor.py:660-730`;
  `src/runtime/next/_internal_runtime/engine.py:101-245`, `planner.py:325-384`, `schema.py:380-395`;
  `src/runtime/next/runtime_bridge_io.py:940-972`; core ADRs `2026-10-19-1` (head) and `2026-10-04-4` (decision, options).
- **events:** `contracts/mission-status/schemas/OpsInvocation.yaml` (head); a grep of `src/` and `contracts/` for
  charter, governance, pack version and template hash.
- **wayfinder:** a grep of `docs/` for pinning, reproducibility, in-flight work; `docs/context/inception-dossier.md:292-312`.
- **composer:** one grep only.
- **Probes:** installed `spec-kitty` 4.0.0rc9, in
  `/tmp/claude-0/-home-user/8e7878bc-ed16-58f9-9a0e-caec07f98b23/scratchpad/rosetta/probe/r4/` (commands in section 2.9).

## 2. Findings, by architectural significance

### 2.1 A running Mission is not pinned to a charter, in intent or in code

| # | Finding | Tag | Reference |
|---|---|---|---|
| F1 | There is one active charter per project and no separate charter per Mission. "For this Mission, also include X" is done by the client, in the active charter it registered or in the activation context it passes. | [DECISION] ADR-0033 decision 4, Accepted 2026-10-26 | charter `docs/adr/0033-local-active-charter-is-source-of-truth.md:64` |
| F2 | The conceptual model repeats it ("no separate charter per mission run") and says newly required or locked items "apply when the charter is next read". | [INTENT] `doc_status: active` | charter `docs/context/conceptual-model.md:353-374` |
| F3 | No charter document read states what a Mission already in flight should see when packs or activation change. A search of `docs/` for in-flight, mid-mission, running or ongoing Mission found only unrelated hits (pack commit swaps, sibling work). | [UNCERTAIN] absence of evidence in what was searched | probe: `grep -rn -i -E "in flight\|in-flight\|mid-mission\|running mission\|ongoing mission" docs` in charter |
| F4 | Core (Python charter) reads the activation ledger and packs from disk on every context read. A deactivation made after a Mission was created changed the next context read at once: 38 directives before, 37 after, with no Mission-level pin consulted. | [IMPL] Python charter, by probe | section 2.9, probe P3 |
| F5 | The read is of the **repository root checkout's working tree**, uncommitted edits included. A linked worktree on a branch whose committed `activation.yaml` has no deactivation still read 37 directives. So a lane worktree does not carry "its" charter either. | [IMPL] Python charter, by probe; consistent with core ADR `2026-10-04-4` option 5 ("Commands in any linked worktree read `.kittify` from the repository root checkout") | section 2.9, probe P4; core `docs/adr/4.x/2026-10-04-4-upgrade-writes-project-global-state-once.md` (Considered Options 5) |
| F6 | The intended service is the same: a pure read model whose answer is "a function of its inputs and the depth", with no cached last-good answer. Every read fingerprints its inputs and rebuilds or refuses `stale_input`. A change is therefore visible at the next read by design. | [DECISION] ADR-0011 decisions 1, 3, 4, Accepted 2026-10-27 | charter `docs/adr/0011-seam-runtime-fail-closed-daemon-and-freshness.md:77,93` |

Reading of F1 to F6 together: **"a Mission sees a charter change at its next step" is decided for the active charter
as a whole (F1, F6) and is what both implementations do (F4, F5), but its consequence for a Mission in flight is not
written down anywhere I read.** It follows from "one active charter, read live". [INFERENCE]

### 2.2 What a Mission run does pin: its mission template, not its governance

| # | Finding | Tag | Reference |
|---|---|---|---|
| F7 | Core's runtime freezes the mission template (the step sequence) when a run starts: it copies the YAML bytes to `mission_template_frozen.yaml` in the run directory and stores their SHA-256 as `template_hash`. It plans every later step from the frozen copy, "not the live file". | [IMPL] core runtime | core `src/runtime/next/_internal_runtime/engine.py:150-166, 227-234, 450-451` |
| F8 | If the live template later differs, the next decision is `blocked` with "Template changed during active run. Migration required." | [IMPL] core runtime | core `src/runtime/next/_internal_runtime/planner.py:332-380` |
| F9 | The run directory is `.kittify/runtime/runs/<run_id>`, and `.kittify/runtime/` is gitignored. The freeze is local to one clone and is not durable evidence. | [IMPL] core | core `engine.py:101-104`; core `.gitignore:64` |
| F10 | `MissionPolicySnapshot` is persisted with the run, but it holds only `strictness`, `default_route` and `extras`. It holds no charter, pack or activation identity. | [IMPL] core | core `src/runtime/next/_internal_runtime/schema.py:385-390` |

So two things that the charter model treats as one offering are handled in opposite ways in core today: the
mission-type recipe is frozen per run and a change blocks the run; directives, tactics, profiles and the rest are
read live and a change passes silently. I found no document that states this asymmetry as a choice. [INFERENCE]
In the charter model a mission type is an ordinary activatable kind (`selected.mission_type`,
`ActivationConfig.yaml` description), which makes the asymmetry more visible. [INTENT + INFERENCE]

### 2.3 Is the governing charter recorded on Mission events or status? No

| # | Finding | Tag | Reference |
|---|---|---|---|
| F11 | Whether a runtime event cites which governance applied (pack ids, versions, artifact URNs) is an **open question**, owner "Operator, with spec-kitty-events". Whether a governance change itself becomes a ledger event is a second open question. | [INTENT] open, undecided | charter `docs/plans/open-questions.md:40-41` |
| F12 | The division of labour if it is done is stated: the event "carries identifiers the charter contract defines (artifact URNs, pack ids and versions), copied into a payload that spec-kitty-events defines". The charter service never writes to the ledger. | [INTENT] `doc_status: draft`, status label "decided in core, code not caught up yet" | charter `docs/architecture/events-and-ledger.md:81-88` |
| F13 | A new Mission's `meta.json` has no charter, pack or activation field. Its only revision-like field is `mission_base_sha` (a git commit). | [CONSUMER] by probe | section 2.9, probe P2 |
| F14 | The `MissionCreated` and `SpecifyStarted` rows written at create carry no charter identity. | [CONSUMER] by probe | section 2.9, probe P2 |
| F15 | In events, no status, lifecycle or diary module mentions charter or governance. The only governance-flavoured fields are `governance_scope` on the profile-invocation payload and the retrospective's `charter_override` token. | [CONSUMER] by grep, not an exhaustive schema read | events `src/spec_kitty_events/profile_invocation.py:60`, `retrospective.py:68` |
| F16 | The one place core records a governance digest is the Op record: `OpStartedEvent.governance_context_hash`, "first 16 hex chars of SHA-256" of the rendered context text. | [CONSUMER] core | core `src/specify_cli/invocation/record.py:55`; `executor.py:694` |
| F17 | The Mission Status read contract leaves that field out on purpose, as "internal routing state", and its closed schema makes a payload carrying it invalid. | [CONTRACT] events `mission-status` | events `contracts/mission-status/schemas/OpsInvocation.yaml:7-10` |
| F18 | That hash did not move when the governing set changed in my probe: it is a hash of the `text` member, which was identical before and after the deactivation (`7deccb5fad0cf007` both times). The project had no `charter.yaml` (mode `missing`), so this shows the hash is not a digest of the resolved set; I did not test a project with a compiled charter. | [IMPL] by probe, limited to mode `missing` | section 2.9, probe P3 |

Net: after the fact, nothing in a Mission's durable record says which charter revision governed a step. The nearest
proxies are git history of `.kittify/charter/activation.yaml` plus the installed CLI version (for the bundled
built-in pack), and both are indirect. [INFERENCE] The git proxy is weakened by F5: the read uses the working tree,
so an uncommitted activation change governs steps without ever being in history.

### 2.4 Identities that exist: a comparison

| Identity | Charter intent / decision | Charter contract 0.2.0-SNAPSHOT | Core (Python charter) today |
|---|---|---|---|
| **Pack version** | `pack_version`, PEP 440; a replacement must move it forward ([DECISION] ADR-0081 d2, Accepted) | `PackRegistration.version`, `OfferingPack.version` [CONTRACT] | `pack_version` required for built-in only, optional for org and project ([IMPL] `pack_descriptor.py:56-58, 144-147`) |
| **Pack content revision** | "The committed artifact is the pin, not the content"; rev never a floating ref ([DECISION] ADR-0005 d3, d8) | `PackRegistration.revision`: `sha256:` over the stored tree, also the `ETag` of `getPack` [CONTRACT] | `tree_digest` (clean-tree-sha256) and `snapshot_sha256` in `packs/<pack>.source.yaml`, both must match ([IMPL] `pack_pin.py:16-22`) |
| **Version-to-revision binding** | `(pack_version, revision, registeredAt)` history per pack; the same version with another revision is `409 pack_version_conflict` ([DECISION] ADR-0065 D9) | refusal code only; the history is not a read [CONTRACT, not verified in full] | none found |
| **Per-file hash** | per-constituent `content_hash` in the derived `pack-manifest.yaml`; a stale hash is refused ([DECISION] ADR-0042, ADR-0005 d3) | refusal `manifest_stale` (per ADR-0042 text) | `content_hash`, `manifest_hash` in `pack_manifest.py` |
| **Pack source pin** | config-level lockfile, one entry `{source, rev, snapshot_sha256}` per registered pack, "the single reproducibility fact" ([DECISION] ADR-0005 d3) | `PackSourceRecord`: "answered and never persisted (there is no lockfile in this version)" [CONTRACT] | pin lockfiles for built-in and internal in the core repo only; `commit` always a 40-hex SHA |
| **Activation revision** | not named in ADR-0033 | `Activation.revision`: `sha256:` over the RFC 8785 (JCS) form of the canonical config; two writes of the same document give the same tag [CONTRACT] | none: `activation.yaml` has no version or revision field; identity is git history only ([IMPL], probe P1) |
| **Closure identity** | each effective answer "is tied to both the document and the offering" ([DECISION] ADR-0020 D7 text, line 357) | `governanceFingerprint`: the `charter-closure/v1` digest of the closure's packs (configured id, level, files), required on every effective read [CONTRACT] | none found |
| **Whole-source identity** | fingerprint per read ([DECISION] ADR-0011 d4) | `ServiceInfo.sourceFingerprint` and the `Charter-Source-Fingerprint` header, on verified 200 answers only [CONTRACT] | none found |
| **Resolved-answer identity** | n/a | `ETag` of each effective read: revision + closure digest + normalized query + a recipe version (v4) [CONTRACT] `headers/EffectiveETag.yaml` | Op record's 16-hex text hash (F16) |

Observations:

- F19. The service contract already gives a two-part identity for "what governed this answer": the activation
  `revision` plus `governanceFingerprint`. The contract says so in words: "With revision, it ties the answer to both
  the document and the packs of its closure." [CONTRACT] charter `contracts/charter/schemas/EffectiveActionContext.yaml:66-74`.
  The service computes it (`ClosureQueries.java:47`). [IMPL] seen by grep only.
- F20. These are exactly the "identifiers the charter contract defines" that F12 says an event would copy. But F12
  names "artifact URNs, pack ids and versions"; it does not name `revision` or `governanceFingerprint`. Whether the
  intended citation is the version labels or the content digests is not stated. [UNCERTAIN]
- F21. All these digests are declared "opaque to consumers, who compare it and never parse it"
  (`Sha256Digest.yaml`). A digest can therefore tell you that governance changed, not what it was. [CONTRACT + INFERENCE]
- F22. Three unrelated digest recipes are in use and are not interchangeable: core's `clean-tree-sha256`, the
  `spec-kitty-snapshot-sha256` of open-packs sidecars ("not interchangeable with core's pin digests",
  open-packs `packs/writing.source.yaml` header), and the service's pack revision and `charter-closure/v1`.
  ADR-0005 d3 decided "the `spec-kitty-snapshot-sha256` recipe is reused verbatim; no competing hash is introduced".
  I did not verify which recipe the service's pack `revision` uses. [UNCERTAIN]

### 2.5 Pack version pins in the active charter: decided, contracted, only partly effective

| # | Finding | Tag | Reference |
|---|---|---|---|
| F23 | The active charter names its packs by id **and version**; upgrades are opt-in per project; the service holds several versions of a pack side by side; a project moves only when it updates its active charter, "and that update is the acknowledgement". | [DECISION] ADR-0033 decisions 6, 7 (6 superseded in part by ADR-0048 on merge order only) | charter `docs/adr/0033-…md:73-79` |
| F24 | The contract has the pin: `ActivationConfig.packs[].version`, optional. "Absent means the version the service holds; with several versions held side by side, the newest." | [CONTRACT] | charter `contracts/charter/schemas/PackPin.yaml:22-27` |
| F25 | Side-by-side versions are not built. The upgrade journey marks "Hold several versions of one pack side by side" as **envisioned**; a registration replaces the whole pack (ADR-0065). | [INTENT] journey table; [DECISION] ADR-0065 | charter `docs/context/user-journeys/09-upgrade-packs.md:84-92` |
| F26 | Consequence, stated by the ADR itself: "An activation's `PackPin.version` can pin a version a forward replace then moves past". A read then serves the held version and reports the dead pin as `pinNotHeld` (`{cid, pinned, held}`); "a stored document is served as stored; what the packs no longer hold is reported, not refused". The next write drops the dead pin and reports it in `droppedPins`. | [DECISION] ADR-0081 consequences; rules E1, W11 (built, PR A0 and PR B, per the rules page) | charter `docs/adr/0081-…md:165`; `docs/architecture/composition-and-activation-rules.md` E1, W11 |
| F27 | So today a version pin does not hold a project on the pinned content. It turns a pack replacement into a visible report. The project is moved to the new content without its acknowledgement, which is the opposite of F23's intent. | [INFERENCE] from F25, F26 | discrepancy D2 |
| F28 | The "outdated pack" notice of ADR-0033 decision 8 is marked **missing** in the journey, and I found no member for it in the contract schemas. | [INTENT] + grep | journey 09 table; grep for `outdated`, `newerVersion` in `contracts/charter/schemas` returned nothing |
| F29 | An activation with no `packs` member builds on "every configured pack", so its closure changes whenever a pack is copied into the configuration root. Packs are "discovered, not configured". | [CONTRACT] `ActivationConfig.packs`; [DECISION] ADR-0038 as cited by the lifecycle page | charter `docs/architecture/service-lifecycle.md` (Freshness) |

### 2.6 Reproducibility

- F30. **Same inputs, same answer** is a stated rule for the service: the in-force resolution "is a pure function";
  the activation's canonical form sorts and deduplicates so equal documents hash equally; `satisfiedBy` and
  `overriddenBy` have a fixed sort order. [INTENT, resolution-model.md `doc_status: draft`] and [CONTRACT] for the
  canonical form. I did not run the service. Not verified by execution.
- F31. Order of declaration is deliberately removed as an input in the service: two sibling packs that define one
  artifact are refused `pack_sibling_conflict` unless one `overrides` entry settles it. Core differs: "core's
  later-declared pack wins". [DECISION] ADR-0048 d9; [IMPL] core, as reported by charter `resolution-model.md` (Pipeline step 2).
  I did not verify the core behaviour myself.
- F32. Core's context read was byte-identical across two consecutive runs in my probe (same SHA-256 of the JSON). [IMPL] probe P1.
- F33. Two inputs to an answer are not part of any pack or activation identity:
  the **load depth** (core's seam "maps a first load to 2, a recorded load to 1"; state lives in the gitignored
  `.kittify/charter/context-state.json`) and the **activation context / mission type and action** of the request.
  The service takes `depth` as a request parameter and echoes it; the `ETag` covers the query. So a past answer is
  identified only by (revision, closure digest, query), not by the first two alone. [DECISION] ADR-0011 d3; [CONTRACT] `EffectiveETag.yaml`.
  My probe could not exercise first-load state: in mode `missing` both runs reported `first_load: True` and no state file was written.
- F34. **Reconstructing a past resolution is not supported by anything I found.** The service keeps no activation
  history (the document is replaced by compare-and-set), holds one tree per pack, keeps only a
  version-to-revision label history, and persists no lockfile. Its documents call it "a pure, rebuildable read
  model of files on disk" with "no event history to migrate". [INTENT] charter `events-and-ledger.md:92-96`; [CONTRACT] `PackSourceRecord.yaml:4`.
  Reconstruction would need the pack trees and the activation document to be recovered from elsewhere (git, a pack
  source at a pinned commit). [INFERENCE]
- F35. In core, the built-in pack at a given time is fixed by the installed CLI version for a consumer, and by
  `packs/built-in.source.yaml` (`commit`, `tree_digest`, `snapshot_sha256`) in the core repo. Org packs are
  directories named in `.kittify/config.yaml`; I found no pin, version requirement or digest for them in the
  activation code I searched (`pack_manager.py`, `org_pack_discovery.py`, `pack_context.py`). [CONSUMER] grep-level; not verified exhaustively.

### 2.7 Provenance of a resolved artefact

| Surface | What a resolved artefact says about its origin | Tag |
|---|---|---|
| Service effective reads | `packId`, `level`, `policy`, a closed `reason`, `satisfiedBy`; the effective graph also lists `LayerOverride` records (artifact, winner `{packId, level}`, loser `{packId, level}`). "Every winner carries its `packId`, `level` and mutability level." | [CONTRACT] `EffectiveContextArtifact.yaml`, `LayerOverride.yaml`, `LayerOverrideSide.yaml`; [INTENT] `resolution-model.md:165` |
| Service, per artefact | No pack version and no revision per artefact. Revision is at answer level only (`revision`, `governanceFingerprint`); pack versions are on the separate closure read (`listActivationPacks` → `OfferingPack.version`). | [CONTRACT] by field lists read |
| Service activation document | "Not in the document, by ruling (2026-10-31): per-entry provenance, context activations and applied presets." | [CONTRACT] `ActivationConfig.yaml:29`; [DECISION] ADR-0020 amendment |
| Core `charter context --json` | each directive, tactic, styleguide, toolguide has `source: built-in` (the level). No pack id, pack version or digest. | [CONSUMER] probe P1 |
| Core `doctor charter-packs --json` | per pack: `pack_id`, `layer`, discovered and valid counts. No version or digest. | [CONSUMER] probe P1 |

### 2.8 Diagnostics

- F36. The service's diagnostics for "the charter no longer matches the packs" are reports, not refusals:
  `staleIds`, `pinNotHeld`, `requiredNotHeld`, `requiredNotInForce`, `denyNotApplied`, `overrideNotApplied`; writes
  return the same verdict as `warnings`. [INTENT, built per the page] charter `resolution-model.md` ("What is in force").
- F37. Concurrent change during one read is a refusal: inputs are digested before and after the load, and a
  difference answers `stale_input`. The page states the residual: "A change after the second digest, or one
  reverted between the two, goes unseen." [INTENT] charter `service-lifecycle.md:150-157`.
- F38. Single-writer is assumed and unenforced: "What enforces it today. Nothing." [INTENT] `service-lifecycle.md:86`.
- F39. Core surfaces defaulting as diagnostics in the context answer (`CATALOG_DEFAULT_APPLIED`, `FALLBACK_APPLIED`). [CONSUMER] probe P1.

### 2.9 Probes (reproducible)

All in `/tmp/claude-0/-home-user/8e7878bc-ed16-58f9-9a0e-caec07f98b23/scratchpad/rosetta/probe/r4/proj` with `spec-kitty` 4.0.0rc9.

```bash
# P1 determinism and provenance
git init -q . && spec-kitty init . --ai claude --non-interactive
spec-kitty charter context --action implement --mission-type software-dev --no-mark-loaded --json > ../ctx1.json
spec-kitty charter context --action implement --mission-type software-dev --no-mark-loaded --json > ../ctx2.json
cmp ../ctx1.json ../ctx2.json          # identical
cat .kittify/charter/activation.yaml   # only mission_type_activations; no version or revision field
spec-kitty doctor charter-packs --json

# P2 does a Mission record a charter revision?
spec-kitty agent mission create probe-mission --mission-type software-dev --friendly-name Probe \
  --purpose-tldr probe --purpose-context "probe pinning" --json
cat kitty-specs/*/meta.json kitty-specs/*/status.events.jsonl   # no charter, pack or activation field

# P3 change during ongoing work
#   before: all_directives = 38, ACTION_ITEM_ATTRIBUTION present, sha256(text)[:16] = 7deccb5fad0cf007
spec-kitty charter deactivate directive ACTION_ITEM_ATTRIBUTION
#   after:  all_directives = 37, absent,                          sha256(text)[:16] = 7deccb5fad0cf007
git status --short            # " M .kittify/charter/activation.yaml": the change is uncommitted
wc -l .kittify/canonical-events.jsonl   # still 1: no event for the deactivation

# P4 which copy governs a linked worktree?
git worktree add -q ../wt -b probe-wt HEAD
cd ../wt && grep -c deactivated .kittify/charter/activation.yaml   # 0: this branch's file has no deactivation
spec-kitty charter context --action implement --mission-type software-dev --no-mark-loaded --json
#   all_directives = 37: the repository root checkout's uncommitted file governed
```

## 3. Discrepancies

| # | Between | What differs |
|---|---|---|
| D1 | Intended conceptual semantics vs consumer implementation | The charter model resolves one live active charter for every kind, the mission type included (F1). Core freezes the mission template per run and blocks on drift (F7, F8) while reading everything else live (F4). Neither document set states the split. |
| D2 | Accepted decision vs service implementation | ADR-0033 d7: several pack versions side by side, upgrade opt-in, the update is the acknowledgement. Built: one tree per pack, whole-pack replacement, a dead pin reported and later dropped (F25 to F27). ADR-0081 acknowledges the gap in one line. |
| D3 | Accepted decision vs published contract | ADR-0005 d3: a persisted config-level lockfile is "the single reproducibility fact". Contract: "there is no lockfile in this version"; the resolved git commit is answered once and not kept (`PackSourceRecord`). |
| D4 | Published contract vs consumer implementation | The contract offers `revision` and `governanceFingerprint` on every effective read (F19). Core has no equivalent and consumes neither; its only digest is a truncated hash of rendered text that the read contract excludes (F16, F17). The Python charter is the one in use: the service is not launched by the 4.0.0rc9 CLI as far as I saw (ADR-0055 sequences the cutover; launcher issue #70 "not built yet" per `service-lifecycle.md`). |
| D5 | Accepted decision vs consumer implementation | ADR-0033 d1: local `activation.yaml` is written through to a service copy, with a cold-start comparison. Core: the file is the only copy, and its working tree governs (F5). |
| D6 | Intent vs intent (ambiguity, both reported) | `events-and-ledger.md:83-85` says a traceability event would carry "artifact URNs, pack ids and versions". The contract's own tie between an answer and its governance is `revision` + `governanceFingerprint` (digests, not versions). The two are not reconciled (F20). |
| D7 | Accepted decision vs repositories | ADR-0005 d3 says no competing hash recipe is introduced. Three recipes exist across core, open-packs and the service, and the open-packs sidecar says its digest is not interchangeable with core's (F22). |
| D8 | Historical decision vs newer decision | ADR-0013 d1 and core ADR `2026-10-19-1` make one local activation ledger the single authority; ADR-0020 d5 moved authority to the service; ADR-0033 reversed that to "local wins, visibly". ADR-0033 lists both supersessions. Core's own CLAUDE.md still describes a 4.0 direction in which "the charter service is authoritative for activation and the activation ledger is its mapped local copy" (core `CLAUDE.md`, Modularity SSOT section, citing core ADR `2026-10-16-1` amendments). That reads against ADR-0033 d1 to d3. I did not read core ADR `2026-10-16-1` itself. |

## 4. Limitations and ambiguities

- The Java service was not run. Every statement about its behaviour is from its documents and contract, with two
  greps of the code. "Built (PR B)" and similar labels are the documents' own claims.
- `resolution-model.md`, `events-and-ledger.md` and `service-lifecycle.md` are `doc_status: draft`; the last is
  labelled "design only". The contract is `0.2.0-SNAPSHOT`, not a released 1.0.
- The probe project had no compiled charter (`charter.yaml` absent, mode `missing`) and no org pack. F18 and F33
  are limited by that.
- "Pinned" has three meanings in these sources: a pack source pin (commit + digest), a pack version pin in an
  activation (`PackPin`), and a profile pin (a role bound to a profile, conceptual-model.md:299-311). Only the first
  two concern this report.
- "Revision" has two: the activation's revision (hash of the document) and the pack's revision (hash of the stored
  tree). `governanceFingerprint` is a third thing (the closure's packs). The contract keeps them apart; prose does
  not always.
- The open-packs head I read has `packs/built-in` as a distribution pack (5.8.0) with exact `==3.8.0` ranges on six
  members. Core pins an older open-packs commit (`a79c363…`). I did not compare the two trees.

## 5. Evidence relevant to Wayfinder design sessions

- The charter model has a clear answer for *whose* charter (one per project, F1) and for *when a change takes
  effect on the charter* (at the next read, F6), and an explicit non-answer for *whether an event cites the
  governance that applied* (F11). It has no statement for a Mission in flight (F3).
- A ready-made, contracted identity for "the governance behind this answer" exists: `revision` +
  `governanceFingerprint`, plus the query (F19, F33). It identifies; it does not let anyone recover the content (F21, F34).
- The only run-level freeze in the ecosystem today is core's mission template freeze, with a block on drift
  (F7, F8). It is clone-local and not in git (F9).
- Opt-in upgrade with acknowledgement (ADR-0033 d7) is the one decided mechanism that would stop governance from
  moving under a project. It depends on side-by-side pack versions, which are envisioned and not built (F25).
- Wayfinder itself, at the revision read, says nothing on governance pinning for a Mission. Its only pin statement
  in this area is about the legacy release: "Keep open-packs pinned before Charter contract alignment"
  (wayfinder `docs/context/inception-dossier.md:300`). [INTENT, wayfinder]
- Wayfinder's rulings table lists "Untraceable approval | Governance defect" (`docs/context/architect-rulings-2026-11-29.md:51`).
  I did not read its context; it may bear on F11 to F18.

## 6. Questions requiring Architect judgement

1. When packs or activation change while a Mission is in flight, is "the Mission sees it at its next step" the
   intended semantics, or only the consequence of one live active charter? (F1 to F6)
2. Is core's freeze of the mission template per run (with a block on drift) intended to survive, given that the
   charter model treats the mission type as one more activatable kind resolved live? (D1)
3. Open question 10 of the charter repo: should a Mission event or status row cite the governance that applied? If
   so, by version labels (pack ids and versions, URNs) or by content identity (`revision`, `governanceFingerprint`)? (F11, F12, F20)
4. Is recoverability of a past resolution a requirement, or is identification enough? The service is designed as
   a rebuildable read model with no history (F34).
5. Does ADR-0033 decision 7 (side-by-side versions, opt-in upgrade) still stand as the intended protection, given
   that whole-pack replacement currently moves a pinned project forward with a report only? (D2)
6. Which copy of the activation is the authority for a step taken in a lane worktree or with uncommitted edits:
   the committed file, the working tree of the repository root checkout, or the service copy? (F5, D5, D8)
7. Is the persisted lockfile of ADR-0005 d3 still the intended "single reproducibility fact"? (D3)

## 7. Not verified / could not inspect

- The running charter service: determinism, `stale_input`, `pinNotHeld`, the three digests on a real answer.
- Which digest recipe the service's pack `revision` uses, and whether it equals `spec-kitty-snapshot-sha256`.
- Whether the version-to-revision history (`.history/<packId>.json`) is exposed by any read.
- Core behaviour with a compiled `charter.yaml`, an org pack, or first-load state; whether Op records are written
  for mission steps in an ordinary `spec-kitty next` loop (only the executor code path was read).
- Whether core records the built-in pack's version or digest anywhere in a consumer project. `.kittify/metadata.yaml`
  records the CLI version (`spec_kitty.version: 4.0.0rc9`), which fixes the bundled pack only indirectly.
- Core ADR `2026-10-16-1` and its amendments (cited by core's CLAUDE.md for activation authority), core ADR
  `2026-10-06-2`, and charter ADRs 0012, 0015, 0034, 0036, 0042, 0046, 0048, 0055 beyond their status lines and a
  few grepped lines.
- The events repo's full schema set: only a keyword grep was run, so "no event carries a charter revision" is
  grep-level evidence.
- The pack composer: one grep found a `pack_version_history` collection and nothing on revisions or digests.
- The quickstart (historical) repository was not opened.
