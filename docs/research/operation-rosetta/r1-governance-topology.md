---
title: "R1 — Governance topology"
description: Historical research report on pack levels, derivation, presets, required floors, integrity policies, removal and deactivation in the existing Charter ecosystem.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 2
  label: "R1 Governance topology"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R1 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R1 — Governance topology

Operation Rosetta, researcher R1. Read-only reconnaissance; evidence, not architecture.

## 1. Scope and revisions inspected

| Repo @ sha | What I actually read |
|---|---|
| spec-kitty-charter @ acb4b140b | ADRs in full: 0012, 0030, 0031, 0033, 0041, 0048, 0053 (decisions 1–25). ADRs in part: 0005 (d2), 0013 (decisions), 0020 (status, `ActivationConfig` table, D11), 0038 (decisions, link amendment), 0059 (D3), 0063 (D1–D5), 0081 (decisions 1–10). Frontmatter `decision_status` of all 83 ADRs. `docs/context/conceptual-model.md` (packs, levers, removal, active charter, open-core boundary, open questions). `docs/architecture/composition-and-activation-rules.md` §1, C1–C34, G1, I1–I19, §7 status table. `docs/architecture/resolution-model.md` (grep on levels, layer merge section). `docs/glossary/charter/README.md` and `governance/README.md` (pack-related entries). `docs/guides/enforce-org-presets.md` (grep). `contracts/packs/schemas/pack-descriptor.schema.json`, `contracts/charter/schemas/PackLevel.yaml`, `CharterRefusalCode.yaml` (grep). Java: `service/kernel/.../PackLevel.java`, `service/packs/.../PackCompositionResolver.java` (level rule only). `docs/conformance/divergence-register.md` (DIV-204/205 rows). |
| spec-kitty-open-packs @ f608be11b | `packs/README.md`, every `packs/*/pack.yaml` (level, depends_on, parent_pack), `packs/foundation/policy.yaml`, `packs/internal/presets/base.yaml` (grep), `packs/internal/README.md` (head), `packs/internal.source.yaml`, `charter.lock.yaml` (head). |
| spec-kitty (core) @ 5b8f2318c | `src/kernel/pack_tiers.py`, `src/charter/offering/packs/pack_descriptor.py`, `src/charter/activation/org_charter.py` (model, `extends` chain, fold rules), `.kittify/config.yaml`, `packs/built-in.source.yaml`. Core `CLAUDE.md` "Charter Activation" section (as supplied). |
| spec-kitty-pack-composer @ d40a8bac2 | `server/pack/resolve.go` (ancestor chain), grep of `server/` for level/origin vocabulary. |
| wayfinder @ 0c1b32965 | grep only: `docs/architecture/coordination-semantics.md:130-140`, `invariants.md`, `plans/open-decisions.md` Q-13. |
| quickstart @ 141d273c7 | grep only: `README.md`, `doctrine/DOCTRINE_STACK.md` precedence and `.doctrine-config` sections. |

Not read: ADR-0037, 0042, 0065, 0068, 0076, 0083 bodies; `offering-and-activation.md`; `pack-registration-distribution.md` body; `logical-model.md`; the OpenAPI paths. See §7.

Terminology: I use the charter repo's terms (Charter Pack, Charter Reference Graph/CRG, pack level, derived pack, distribution pack, layer override). "DRG", "doctrine" and "tier" appear below only where the code or file names still carry them (legacy naming).

---

## 2. Findings, ordered by architectural significance

### F1. The answer to the central question: pack level does two jobs, and they have different shapes

**Short answer.** Pack levels are *not* a model of organisational topology. The level is a closed, three-value classification (`built-in`, `org`, `project`) that fixes **cross-level precedence** and a few level-specific permissions. The **derivation structure** between packs is a separate, level-independent directed acyclic graph (`depends_on` plus one `parent_pack`) of arbitrary depth and with any number of packs per level. Organisational depth beyond three can therefore be *expressed as a graph inside one level*, but the governance guarantees that hold *between levels* do not all hold *within a level*. The documents never state how a multi-tier organisation or two peer organisations should be modelled; that is unaddressed, not ruled out.

Evidence for each half:

| # | Statement | Tag | Reference |
|---|---|---|---|
| a | The level set is closed at three in the published contract. | [CONTRACT] | charter@acb4b14 `contracts/packs/schemas/pack-descriptor.schema.json:45-54` (`enum: built-in, org, project`); `contracts/charter/schemas/PackLevel.yaml:6-9` |
| b | The service implements it as a three-member enum whose declaration order is the merge order, with a hard-coded rank switch. | [IMPL] (Java service) | `service/kernel/.../PackLevel.java:6-13`; `service/packs/.../PackCompositionResolver.java:1277-1283` |
| c | Core Python has the same closed triple as a typed 3-tuple and `Literal`. | [CONSUMER] | core@5b8f231 `src/kernel/pack_tiers.py:66,72` |
| d | A new level was explicitly considered and declined: "Our opt-in packs are `org` … no new pack level is added"; the pass "found no behavior a new level would need". | [DECISION] ADR-0053 d1 (Accepted); ADR-0048 open question 1 (Accepted, ruled) | `docs/adr/0053…:95-96`; `docs/adr/0048…:268-272` |
| e | The mutability rule was deliberately stated **over merge order, not over a fixed tier ladder**: "the level binds every later pack: org over built-in, org over org, project over either, and any tier added later." | [DECISION] ADR-0012 d8 (Accepted; superseded in part by 0030/0031 on other points) | `docs/adr/0012…:130-134` |
| f | "A fixed three-tier ladder, or N named tiers" was an explicit rejected alternative: a fixed ladder "leaves org packs free to override each other's locked artifacts. Named, configurable tiers are expressive, but nobody needs them yet; merge order already orders every pack." | [DECISION] ADR-0012, Alternatives | `docs/adr/0012…:189-193` |
| g | Packs compose into a dependency graph "that may form diamonds"; a pack may depend on, or derive from, packs **at its own level or one nearer built-in**. Same-level edges are allowed, so chains inside `org` (or inside `project`) have no depth limit. | [DECISION] ADR-0048 d7 (amended 2026-11-03), d8; rule C10 "Built" | `docs/adr/0048…:170-180`; `composition-and-activation-rules.md` C10 |
| h | The level rule is one-directional only: `rank(target) <= rank(own)`. Nothing limits pack count or chain depth per level. | [IMPL] (Java service) | `PackCompositionResolver.java:1258-1275` |

[INFERENCE] Items (e)–(f) and (a)–(d) pull in different directions and are both accepted. ADR-0012 intends the *integrity* lever to be topology-neutral ("any tier added later"). ADR-0048/0053 then made *composition, layer override and the required floor* level-aware with exactly three levels. The current model is therefore: **integrity is graph-shaped; replacement and requirement are ladder-shaped.**

### F2. What actually depends on the level (and what does not)

| Concern | Depends on level? | Rule | Tag / status |
|---|---|---|---|
| Who may build on whom | Yes, direction only | C10: own level or nearer built-in, else `pack_level_violation` | [DECISION] ADR-0048 d7; Built |
| Same artifact id in two packs, **different** levels | Yes | "Layer override": the level that applies (project over org over built-in) wins **whole**, no field inheritance; allowed only if the artifact is `open` (C17, C18, C21) | [DECISION] ADR-0053 d6, ADR-0059 D3; Built |
| Same artifact id in two packs, **same** level | Yes | "Sibling conflict": refused `pack_sibling_conflict` unless the derived distribution pack names the winner with a descriptor `overrides` entry (C14, C15). No "last loaded wins". | [DECISION] ADR-0048 d9 + amendment 2026-11-18; Built |
| Required floor from governing presets | Yes | Union **across** levels; **within** one level the replacing copy of a preset id wins and "a replaced copy requires nothing" (C29, C31) | [DECISION by operator ruling, recorded in rules page and DIV-205]; Built |
| Preset id held twice at one level | Yes | Refused unless one pack is on the other's `parent_pack` line; then the child's copy wins (C34) | [DECISION] ADR-0048 amendment 2026-11-06; Built |
| Mutability (open / extendable / locked) | **No** | Maximum over the whole closure, order-independent; a pack's declaration counts only for artifacts it or a pack it builds on holds (C22, C23; ruling A15) | [DECISION] ADR-0012 d3/d8, ADR-0063 D3; Built |
| Role pins | **No** | Tighten-only along the closure; two packs of one closure pinning one role differently are refused `role_pin_conflict` | [DECISION] ADR-0030 amendment 2026-11-14 (ADR-0078 d3) |
| Registration / deletion | Yes | Built-in level is read-only (`409 registration_conflict`); org and project are writable (G1) | [IMPL] per rules page "Built (PR A)"; ADR-0081 d8 |
| Compose boundary | Yes | "A compose is one `depends_on` closure at one level", rooted at one level's configured packs, including dependencies nearer built-in | [DECISION] ADR-0053 d6 (amended 2026-11-03) |
| Distribution pack (who may settle a sibling contest) | Yes | Derived per contest level ℓ: reaches every contestant and has no dependent **of level ℓ** | [DECISION] ADR-0048 amendment 2026-11-18 |

### F3. Organisational depth: how many levels exist, per source

| Source | Levels / tiers | Notes | Tag |
|---|---|---|---|
| Charter contract and service | 3: built-in, org, project | Any number of packs at each level in the service: packs are discovered under `<config-root>/packs/<pack>/` "at the level it declares" (ADR-0038 d2, d3). Project content is "a registered pack of level `project`" (ADR-0020 D11). | [DECISION]/[CONTRACT] |
| Core Python | 3: same tokens | `built-in` single-rooted; org = a *list* under `charter_packs.org.packs`; project = one flat root `.kittify/charter-packs/` (glossary "Project layer"). | [CONSUMER] |
| ADR-0005 d2 | Names four requester categories: "Built-in, org, consumer and private packs", tier "derived from the authenticated identity, never a client-set field". | Accepted with amendments; this vocabulary does not reappear in the level enum. | [DECISION], [UNCERTAIN] how it maps |
| open-packs content | Uses 2 of 3: 7 packs `built-in`, 12 packs `org`, none `project` | Probe: `grep -h pack_level packs/*/pack.yaml \| sort \| uniq -c` | [IMPL] of pack sources |
| Pack composer | No levels. `Origin` = `local` / `remote` / `built-in`; a single-parent ancestor chain of arbitrary length with cycle detection | `server/pack/resolve.go:5-11, 77-110` | [CONSUMER] |
| Quickstart (historical) | 2: the shipped `doctrine/` stack, then repository-local `.doctrine-config/` loaded after it, additive, forbidden to weaken the general/operational guidelines | `doctrine/DOCTRINE_STACK.md:138-173` | provenance only |

[INFERENCE] `org` is overloaded. ADR-0053 d1 makes every published opt-in pack (`java`, `python`, `qa`, `spdd`, …) `pack_level: org`, although no organisation authored them as governance. In practice `org` means "neither shipped by default nor the project's own", i.e. a **classification of origin/registration path**, not a statement about an organisation. This is direct evidence for the "merely classify" reading on the middle level.

### F4. Pack derivation and dependency composition

- **Two edges.** `depends_on: [{pack_id (ULID), range (PEP 440)}]` and a single `parent_pack` (ULID or null). [CONTRACT] `pack-descriptor.schema.json:24-36, 55-80`; `pack_level` becomes required when `depends_on` is non-empty (`:160-176`).
- **`parent_pack` meaning shifted.** ADR-0048 d5: "lineage only… sets no load order". Amendment 2026-11-06: it is now "an ordering and a cycle edge as `depends_on` is", still one parent, no version range. The rules page flags this as **⚠ Unclear**: "No ADR records that lineage widens the closure", yet the built resolver walks `parent_pack` into the closure (C1). Qualified references (`<pack-name>::<urn>`) resolve over the `depends_on`-only closure, *not* the parent line (C12). [DECISION] + [IMPL]; discrepancy noted in §3.
- **Fail-closed resolution.** Cycle, unknown dependency, out-of-range version, unresolved parent, level violation, duplicate pack id/name are all refusals (C6–C11). [DECISION] ADR-0048 d4; rules page "Built".
- **Diamonds are intended**; a shared dependency loads once and all declared ranges must overlap (C8). [DECISION] ADR-0048 d8.
- **Distribution pack is derived, never declared.** No descriptor field marks it. [DECISION] ADR-0048 amendment 2026-11-18.
- **Whole-pack deactivation does not exist.** "Switching off a whole pack would be a new activation concept and needs its own ADR." [DECISION] ADR-0048 d18. Pack *uninstall* exists (ADR-0081, Accepted): `DELETE /packs/{packId}`, refused `409 pack_has_dependents` when a pack, an activation naming it, or another pack's artifact reference depends on it.
- **Observed in real packs.** `built-in` pins its six members with `==3.8.0`; `internal` (org) depends on five built-in-level members directly, not on `built-in`; **no pack in open-packs sets `parent_pack`**. [IMPL] probe: `grep -rn "parent_pack" packs/*/pack.yaml` returns nothing at f608be11b. ADR-0048 d15 says "An org pack that refines the built-in distribution names `built-in` as its parent"; the one maintainer org pack does not do so. [INFERENCE] the lineage edge is so far exercised only by tests, not by published content.

### F5. Governing presets and the required floor

- **Requirement is authored as a preset.** A preset item may carry `must_have: true`; a preset with at least one such item "governs", one with none is a convenience preset; "governing" is derived, never declared. [DECISION] ADR-0031 (Accepted, amended 2026-10-28 and 2026-11-11) with ADR-0042.
- **`org-charter.yaml` and `required_<plural>` are retired in the service** and "refused by name"; "the lists exist only in core". [DECISION] ADR-0031 amendment 2026-11-11 (#431).
- **What an organisation can make mandatory** (service model): (1) presence, through must-have items of a governing preset; (2) content integrity, through `policy.yaml` levels (`kind_defaults` and per-URN `artifacts`); (3) who fills a role, through `role_pins`; (4) a fallback profile, locked along the closure (ADR-0068). Requirement and integrity are independent levers; prohibition is "a requirement phrased inversely". [INTENT] conceptual-model "The two levers"; [DECISION] ADR-0031 d3–d4, ADR-0063.
- **The floor is derived, never stored**: `Fl(C) = Req(C) ∪ Lk(C)`; a must-have item no pack holds is dropped and reported (`requiredNotHeld`). [IMPL] per rules C31, C32, I6.
- **Enforcement scope is one project.** "Cross-repository policing is out of scope"; multi-tenant hosting, the "who is out of date" view and org reporting are named commercial. [DECISION] ADR-0031 d5; [INTENT] conceptual-model "The open-core boundary".
- **Upgrades never rewrite a project's active charter**; "an admin proposes, and the project's update is the acknowledgement"; newly required or locked items apply when the project re-registers. [DECISION] ADR-0033 d3, d7.
- **Real example.** `packs/internal/presets/base.yaml` carries 18+ `must_have: true` items; `packs/foundation/policy.yaml` locks exactly one artifact (`agent_profile:generic-agent`). No other pack names a policy file. [IMPL] of pack sources.

### F6. Integrity policies

- Three levels as operation sets: `open` (override, enhance, remove, deactivate), `extendable` (enhance, remove; no override), `locked` (nothing). [DECISION] ADR-0012 d1 as superseded in part by ADR-0030 d3.
- "Tighten, never loosen": anyone further down may raise a level, never lower it. Implemented as a maximum over the closure, so order cannot matter (C22, C23, I4). [DECISION] ADR-0012 d3, ADR-0063 D3.
- **Scope limit (ruling A15):** a pack's lock counts only for artifacts held by it or by a pack it builds on, "not those of an unrelated pack that shares the closure". [DECISION by operator ruling, rules page C22; scenario "A15 – a project pack's kind default locks its own and its ancestors' directives, not an unrelated pack's"].
- **Consumers lost their veto** by design: "Today a project can refuse an org pack's replacement of a built-in by withholding the sanction. Under this decision the owner's level alone permits it." [DECISION] ADR-0012 Consequences. Revisit trigger listed: "Projects ask for their veto back".
- An unreadable named policy file makes the pack unreadable; "a lock that cannot be read is never taken as `open`". [DECISION] ADR-0063 D4.
- Still reserved / not built: role locks; the built-in pack's own policy file with `extendable` kind defaults and the `replaceable-builtins.yaml` migration (ADR-0012 d5; ADR-0063 open question 2). Core still reads `replaceable-builtins.yaml` (probe: `grep -rln replaceable-builtins src --include=*.py` in core lists 5 modules). [CONSUMER]

### F7. Conflicting authorities: what happens when two packs or levels disagree

| Disagreement | Outcome | Tag |
|---|---|---|
| Two levels define one artifact id | Later level replaces whole, if `open`; else `override_not_permitted` (`500` on read, `422` at registration) | [DECISION] ADR-0059 D3; C21 |
| Two same-level packs define or override one id | Refused; only the contest's distribution pack may settle; two distribution packs' entries are refused even if they agree | [DECISION] ADR-0048 amendment 2026-11-18 |
| Two same-level packs **enhance** one artifact or step | Both compose (enhancement only adds) | [DECISION] ADR-0048 amendment 2026-11-08; ruling A14 |
| Two packs declare different mutability for one artifact | Strictest wins | [DECISION] ADR-0063 D3 |
| Two packs pin one role to different profiles | Refused `role_pin_conflict` | [DECISION] ADR-0078 d3 via ADR-0030 amendment |
| Two unrelated same-level packs hold one preset id | Refused `pack_sibling_conflict`; no `overrides` entry can settle a preset | [DECISION] ADR-0048 amendment 2026-11-06; C34 |
| Project deny list names a required or locked artifact | Refused `409` (`artifact_required` / `artifact_locked`), naming the pack; relaxed when an active override satisfies a required (not locked) artifact (W26) | [IMPL] per DIV-204; ADR-0059 amendment R6 |
| Local `activation.yaml` vs the service's copy | "Local wins, visibly" | [DECISION] ADR-0033 d3 |
| Core Python, two org packs declare one URN | "the later-declared pack wins for every URN" (core `59d190a7`) | [CONSUMER]; recorded as a divergence (`docs/conformance/divergences.yaml:1105`) |

[INFERENCE] The service's stated principle is "Explicit rulings, never accidental order" (rules page preamble; invariant I1). Authority conflicts are resolved by *refusal plus an explicit settlement by a pack that sits above the contestants in the dependency graph*, not by precedence among peers.

### F8. Removal versus deactivation

- **Two acts with different owners and reach.** Removal: pack-wide, by a derived pack, one named artifact at a time, "absent from every project that uses the derived pack". Deactivation: one project's choice, persisted in its active charter. [DECISION] ADR-0030 d1 (Accepted).
- Removal is allowed on `open` and `extendable`, refused on `locked`. "Only `locked` is fully protected." No filter-based removal. [DECISION] ADR-0030 d3, d4.
- **Removal is ruled but not built and has no representation**: "The shape of a removal entry… and how a removal reaches the write surface, are left to later records" (ADR-0030 d7); rules page C26 "Ruled, not built". [DECISION] vs [IMPL] gap.
- Deactivation is a deny list changed only by the user's explicit choice (ADR-0013 d2–d3; I7). In the service an absent selection key now means **none**, so "deactivation is expressed by activating nothing" (ADR-0053 d10), a breaking change from core's "absent means all".
- A third, separate act exists: **pack uninstall** (ADR-0081) and artifact `DELETE` by the pack's own author (G10). Neither is "removal" in the ADR-0030 sense.

### F9. Can a 4+ level organisation be expressed? (company > division > department > team > project)

[INFERENCE, assembled from the rules above; not stated in any document, not run against the service]

It can be *encoded* as a chain of `org`-level packs (company ← division ← department ← team via `depends_on` and/or `parent_pack`), then a project pack. What carries through the chain and what does not:

| Guarantee | Along a same-level chain | Evidence |
|---|---|---|
| Locks tighten down the chain; a lower pack cannot loosen | Holds | C22/C23: maximum over closure, level-independent; A15 covers "packs it builds on" |
| A division may replace the company's version of an `open` artifact | **Not as a layer override.** Same id at the same level is a sibling conflict; only a pack depending on both and with no same-level dependent can settle it. A child redefining its own parent's artifact is a contestant, so it cannot settle its own contest. The available route is a CRG `overrides` edge from a differently-named artifact (C27) or `enhances`. | C14–C16; ADR-0048 amendment 2026-11-18 ("is not one of the contestants") |
| Company must-haves survive lower tiers | **Only if lower tiers use different preset ids.** A child pack's copy of the *same* preset id replaces the parent's and "a replaced copy requires nothing". Across levels the same situation is a union. | C29, C31; DIV-205 |
| Each tier can add its own governing preset | Holds (different ids are unioned) | C31 |
| Role pins | Tighten-only; a conflicting pin anywhere in the closure is refused | ADR-0030 amendment 2026-11-14 |
| Who "wins" is visible per tier | Reads report `packId` and `level` only; four org packs all report `org` | resolution-model "Every winner carries its `packId`, `level`" |

[UNCERTAIN] Invariant I19 says "Adding a pack, or a copy of a preset, to a closure never removes an item from `Req(C)`", while C29/C31 say a same-level replacing copy makes the replaced copy require nothing. I could not reconcile these two sentences from the text; I did not run the service to see which holds.

### F10. Can two peer organisations collaborate on one project?

[INFERENCE from the rules; no document discusses it]

- **Admitted mechanically.** An activation document's `packs` is a list of roots; the service composes the closure of all of them (C2). Core's `charter_packs.org.packs` is likewise a list. Two unrelated org packs can be co-configured.
- **Requirements add.** Each organisation's governing presets (distinct ids) union into the floor (C31).
- **Locks do not reach sideways.** Organisation A cannot lock organisation B's artifacts (A15), but both can lock shared built-in artifacts they both build on; the strictest wins.
- **Direct disagreement is a refusal, not a precedence.** Same artifact id, same preset id, or different role pins → refused. The only settlement mechanism is a third pack that depends on both peers and that no org-level pack depends on (a joint "distribution" pack at org level). A *project*-level pack does not qualify as the distribution of an org-level contest: "A dependent at another level does not count" is written to keep the org distribution in place, and the project pack's own same-id artifact would instead be a layer override (C17), which replaces both peers' versions if they are `open`.
- **No notion of peer authority exists.** There is no organisation identity in the model: a pack has an id, a name, a version and a level. Nothing records which organisation a pack belongs to, so "two orgs" and "one org with two packs" are indistinguishable. [INFERENCE from `pack-descriptor.schema.json` properties.]
- **Tenancy is explicitly undecided** for the hosted option (ADR-0041 context; ADR-0061; issue #396). [DECISION, deferred]

---

## 3. Discrepancies

| # | Between | Discrepancy | References |
|---|---|---|---|
| D1 | Historical decision vs later decisions | ADR-0012 d8 states the governance rule "over merge order, not over a fixed tier ladder… and any tier added later". ADR-0048 d9 then removed merge order among same-level packs, and the required floor and layer override became three-level-specific. Both Accepted; 0012's partial-supersession notes name only 0030/0031. | ADR-0012:130-134; ADR-0048 d9; rules C17, C31 |
| D2 | Intended semantics vs service implementation | `parent_pack` "lineage only… sets no load order" (ADR-0048 d5, original text stands) vs amendment 2026-11-06 and the built resolver, which walk it into the closure, order by it and treat it as a cycle edge. The rules page itself marks this ⚠ Unclear. | ADR-0048:79-86, 166-167; rules C1 |
| D3 | Intended semantics vs service implementation | Removal by a derived pack is an accepted concept (ADR-0030) and appears in the conceptual model and glossary as something a derived pack "may do", but has no file shape, no write path and no code (C26 "Ruled, not built"). | ADR-0030 d7; rules C26 |
| D4 | Design doc vs decisions | `conceptual-model.md` "Open questions" (updated 2026-11-15) still lists required-list compatibility, governing-vs-convenience presets and the empty active charter as open; ADR-0031's amendments and ADR-0053 d10 answered all three by 2026-11-11. | conceptual-model.md:402-418; ADR-0031:36-63; ADR-0053 d10 |
| D5 | Service contract vs consumer (core Python) | Core's `PackDescriptor` is `extra="forbid"` and has no `depends_on`, `mutability_policy`, `fallback_profile` or `schema_version`. Probe (installed 4.0.0rc9, `load_pack_descriptor` on open-packs@f608be1): `built-in`, `foundation`, `internal`, `java` all REFUSED with `extra_forbidden`. Core pins open-packs at an older commit (`a79c363`), so this is a pin lag, but it shows core cannot read the composition model at all today. | core `pack_descriptor.py:88-130`; `packs/built-in.source.yaml` |
| D6 | Service vs consumer | Same-level conflict: service refuses (`pack_sibling_conflict`); core "later-declared pack wins". Registered as a divergence. | `docs/conformance/divergences.yaml:1105`; ADR-0048 Status |
| D7 | Service vs consumer | Requirement authoring: service derives the floor from preset `must_have`; core still authors `required_<plural>` in `org-charter.yaml`, folds multiple org policies by union, and supports an `extends:` chain between org packs (single base, cycle-checked, base first). The service retired `org-charter.yaml`; `extends` has no named successor in the texts I read (`parent_pack` is the nearest). | core `org_charter.py:170-177, 554-640`; ADR-0031 amendment 2026-11-11 |
| D8 | Service vs consumer | Absent activation key: service "means none" (ADR-0053 d10); core "absent means all" for most kinds (core CLAUDE.md, `effective_when_absent`). | ADR-0053 d10; DIV-203 |
| D9 | Decision vs pack content | ADR-0048 d15: an org pack refining the built-in distribution names `built-in` as its parent. No open-packs pack sets `parent_pack`; `internal` depends on members directly. | open-packs `packs/internal/pack.yaml` |
| D10 | Within the rules page | I19 (requirements only tighten when a preset copy is added) vs C29/C31 (same-level replaced copy requires nothing). | rules I19, C29, C31 |
| D11 | Within the decisions | "Locked implies required" (ADR-0012 d7, code) vs logical model "a `locked` artifact is not thereby required". Flagged ⚠ Unclear by the rules page (C32). | rules C32 |
| D12 | Glossary vs decisions | Glossary "Three-layer CRG" says org and project tiers "may only extend or annotate shipped nodes — they cannot remove or reclassify them"; ADR-0030 allows removal and ADR-0059 D3 allows whole replacement of `open` artifacts. The entry carries no `canonical` status marker and names a core function. | glossary/charter "Three-layer CRG" |
| D13 | Consumer (composer) vs contract | Pack composer has no pack level; it classifies by `origin` (`local`/`remote`/`built-in`) and resolves an arbitrary-depth single-parent chain with an implicit built-in root. | composer `server/pack/resolve.go` |

## 4. Limitations and ambiguities

- **`org` has no organisational content.** No field identifies an organisation, an owner or an authority; the level token is the only trace. Vendor stack packs and a company's governance pack are the same thing to the model.
- **"Compose" is defined per level**, but activations root at arbitrary pack lists and the built closure spans levels. The amended wording ("rooted at one level's configured packs and includes dependencies at levels nearer built-in") leaves a mixed-level root set underspecified in the ADR text; the rules page handles it by making sibling contests per level.
- **Same-level derivation is weaker than cross-level derivation** in two ways (F9): no replacement of a parent's artifact by the same id, and requirement replacement instead of union for a re-declared preset id. Whether that asymmetry is intended is not stated anywhere I read.
- **Project level cardinality.** The service allows many project-level packs; core has one project root. No document says whether several project-level packs are meant to be normal.
- **ADR-0005's "consumer and private packs"** and "requester tier derived from authenticated identity" have no visible counterpart in the level enum.
- **Governance ends at the project boundary by design** (open-core). Any topology-wide guarantee ("every team in division X has Y") is declared out of scope, so the model never needed an organisation tree.
- **Several rules are operator rulings recorded only in a `draft` architecture page** and mission decision files (C29/C31 within-level rule, A15, C34), not in an ADR body. I tagged them as decisions by ruling, but their record status is weaker than an ADR.

## 5. Evidence relevant to Wayfinder design sessions

- Wayfinder states "The engine introduces no special entity per organisational level. Restrictions on hierarchy may be policy… That policy is held by Charter" (wayfinder@0c1b329 `docs/architecture/coordination-semantics.md:135-138`; Q-13 answered "Yes"). [INTENT] The Charter model as read here has **no construct for a hierarchy policy** of that kind: pack levels govern packs, not Missions or organisational units. This is an absence, not a contradiction.
- The Charter side already contains a topology-neutral precedent: integrity as a monotone maximum over a dependency closure with an ownership scope limit (C22, A15). It needs no levels.
- The Charter side also contains ladder-bound rules (layer override, floor union, sibling settlement, built-in read-only) that reference exactly three named levels in contract, Java and Python.
- The "refuse, then let a pack above both settle explicitly" pattern (F7) is the only conflict-resolution mechanism between peers; there is no negotiation, weighting or delegation construct. Core's `#2594` "delegated governance" is mentioned once as a revisit trigger in ADR-0012 and not designed.
- Adoption-without-losing-autonomy is the first stated principle (conceptual-model "Guiding principles"), yet ADR-0012 knowingly removed the project's veto over an owner-permitted override. Both are on record.
- Deployment tenancy (one team per deployment vs many) is open (#396) and interacts with any multi-organisation reading.

## 6. Questions requiring Architect judgement

1. Is `pack_level` meant to remain a closed three-value **precedence class**, with organisational structure expressed only through the dependency graph inside a level? Or is ADR-0012 d8's "any tier added later" still a live intention?
2. Is the within-level versus across-level asymmetry intended: a same-level child's copy of a preset id *replaces* the parent's must-haves, while a later level's copy *adds* to them? (And how does I19 read against it?)
3. Should a derived pack at the *same* level be able to replace its parent's `open` artifact by id, as a pack at a later level can? Today it is a sibling conflict the child cannot settle itself.
4. Is `org` intended to mean "an organisation's governance" or "any registered, non-default pack"? ADR-0053 d1 uses the second; the glossary and guides use the first.
5. For two peer organisations on one project: is refusal-until-a-joint-pack-settles the intended answer, or is this case simply not yet considered?
6. Does `parent_pack` still have a meaning distinct from `depends_on` after the 2026-11-06 amendment (beyond single-valued lineage, preset inheritance and its exclusion from qualified-reference scope)?
7. Removal (ADR-0030) has been accepted since 2026-10-26 with no representation. Is it still intended now that the built-in split delivered the "broad case"?
8. Does "locked implies required" hold (rules C32 ⚠)?
9. What replaces core's org-pack `extends:` chain semantics once `org-charter.yaml` is gone from core as well?

## 7. Not verified / could not inspect

- I did not run the Java service; every "Built" status is taken from the rules page's own status table (stated as of branch `issue-291-activation-writes` plus later dated notes), cross-checked only for the level rule in `PackCompositionResolver.java`.
- F9 and F10 are paper derivations from the rules; no multi-tier or two-org fixture was composed. I did not search the scenario corpus for such fixtures beyond the A14/A15 trace rows.
- Not read: ADR-0037, 0042, 0065, 0068, 0076, 0083 bodies; `logical-model.md`; `offering-and-activation.md`; `pack-registration-distribution.md` body; OpenAPI path files; `policy.schema.json` and `preset.schema.json` bodies; the layer-merge mission's decision files cited by the rules page.
- Core Python behaviour was read from source at the pin and from the supplied CLAUDE.md; the one probe ran against the installed editable 4.0.0rc9 (`/home/user/spec-kitty`), not the pinned worktree, though `pack_descriptor.py` fields match at the pin.
- Whether core's pinned open-packs commit `a79c363` predates `depends_on` in pack descriptors: not verified (commit not inspected).
- The pack composer and Wayfinder were grepped, not read through.
- Issue trackers (#145, #358, #396, #2594) were not consulted; statements about them come from the documents that cite them.
