---
title: "R2 — Charter Reference Graph: relationship semantics"
description: Historical research report on the relationship kinds of the Charter Reference Graph and what each one actually does in contract, service source and consumer.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 3
  label: "R2 Reference graph semantics"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R2 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R2 — Charter Reference Graph: relationship semantics

Researcher report for Operation Rosetta. Read-only reconnaissance; evidence, not architecture.

Naming note: the graph is the **Charter Reference Graph (CRG)** in the charter repo's documents. Code and schemas
still say `DRG` (`DrgEdge`, `DRGEdge`, `DoctrineGraph`, `src/charter/offering/drg/`). That is legacy naming and is
reported as found.

Repos cited as: **charter** = spec-kitty-charter@acb4b140b, **core** = spec-kitty@5b8f2318c,
**open-packs** = spec-kitty-open-packs@f608be11b, **composer** = spec-kitty-pack-composer@d40a8bac2,
**wayfinder** = wayfinder@0c1b32965, **quickstart** = quickstart@141d273c7.

---

## 1. Scope and revisions inspected

Read in full or in the relevant sections:

- charter ADRs (status as each states it): 0025 (Accepted, amended, superseded in part), 0027 (Accepted, amended,
  superseded in part), 0028 (Accepted), 0045 (Accepted 2026-11-18), 0059 (Accepted; D2, D3, amendments 2026-11-06 and
  2026-11-09), 0064 (Accepted, amended; decisions 10 to 13), 0078 (Accepted; decision 5). Header/decision lists only:
  0050 d22, 0053, 0077 d5/d6, 0082.
- charter design docs: `docs/architecture/logical-model.md` (doc_status **draft**; CRG section, lines 366-465),
  `composition-and-activation-rules.md` (doc_status **draft**; notation, W19, C27/C28, E4-E12, I12/I13, status table),
  `resolution-model.md` (doc_status **draft**; greps only), `docs/context/conceptual-model.md` (doc_status **active**;
  "Relationships"), `docs/glossary/charter/README.md` (enhances/overrides entries), `docs/api/service-contract.md`
  (profile-read divergences), `docs/conformance/divergence-register.md` (DIV-108, 207, 222-225, 235, 615-617).
- charter contracts: `contracts/charter/schemas/{Relation,TaxonomyRelation,EffectiveGraphEdge,GovernanceEdgeWords,
  LineageLink,EffectiveContextArtifact}.yaml`, `contracts/charter/paths/packs_packId_relationships.yaml`,
  `contracts/packs/schemas/{graph-shard,org-fragment}.schema.json`.
- charter service (Java): `kernel/domain/{RelationType,Directionality,EndpointTable}.java`,
  `activations/domain/{CascadeRules,EffectiveSet}.java`, `packs/application/{Reachability,ActionContextWalk,
  GovernanceWalk,TensionsInForce}.java` (headers and the relation sites), `packs/domain/{ComposedRelations,
  MergedRelations,EnhancementCompose}.java`, `packs/domain/rules/RelationRules.java`,
  `profiles/domain/resolution/{ProfileInheritance,ProfileEnhancementMerge,package-info}.java`.
- core (Python charter): `src/charter/offering/drg/{models,query,validator,merge,org_pack_loader}.py`,
  `src/charter/activation/{cascade,consistency_check}.py`, `src/charter/offering/agent_profiles/repository.py`,
  `docs/adr/3.x/2026-05-16-1-doctrine-layer-merge-semantics.md` (Decision section).
- open-packs: every `*.graph.yaml` and `drg/fragment.yaml` under `packs/` (counted by script, sampled by eye).
- composer, wayfinder, quickstart: keyword greps only.

Not run: the Java service, any test suite.

---

## 2. Findings

### F1. The catalogue: 14 relations in the service, 15 in core, and they are not the same set

[IMPL, charter service] `RelationType` is a closed enum of 14 constants: `requires, suggests, applies, scope,
vocabulary, instantiates, refines, specializes_from, enhances, overrides, reconciles_tension, rejects, tension,
implemented_by` (charter `service/kernel/src/main/java/ai/speckitty/charter/kernel/domain/RelationType.java:21-57`).
All are `DIRECTED` except `tension` (`BIDIRECTIONAL`). `implemented_by` is flagged `derived`.

[CONTRACT] `Relation.yaml` lists 13 (all but `implemented_by`); `TaxonomyRelation.yaml` lists all 14; the pack
schemas `graph-shard.schema.json` and `org-fragment.schema.json` list the same 13 as `Relation.yaml`
(charter `contracts/charter/schemas/Relation.yaml:10-23`, `TaxonomyRelation.yaml`, `contracts/packs/schemas/*`).

[IMPL, Python charter] core's `Relation` has 15: the service's 13 authored ones **minus** `tension`, **plus**
`replaces`, `delegates_to`, `in_tension_with` (core `src/charter/offering/drg/models.py:134-148`). It has no
`implemented_by`.

[DECISION] `impacts`, `replaces` and `delegates_to` are retired as relations (charter ADR-0077 decision 6, Accepted);
`tension` replaces `in_tension_with` (ADR-0028 d2 and ADR-0045 d2, both Accepted).

| Relation | charter service | charter contract (`Relation`) | core Python | authored in open-packs (edges in graph documents; 1,834 total) |
|---|---|---|---|---|
| requires | yes | yes | yes | 506 |
| suggests | yes | yes | yes | 639 |
| scope | yes | yes | yes | 329 |
| rejects | yes | yes | yes | 299 |
| refines | yes | yes | yes | 25 |
| instantiates | yes | yes | yes | 11 |
| specializes_from | yes | yes | yes | 7 |
| tension | yes | yes | no (`in_tension_with`) | 6 (foundation only) |
| reconciles_tension | yes | yes | yes | 6 (foundation only) |
| enhances | yes | yes | yes | 5 (spdd only; all `step_enhancement → action`) |
| vocabulary | yes | yes | yes | 1 (writing) |
| applies | yes | yes | yes | **0** |
| overrides | yes | yes | yes | **0** |
| implemented_by | yes (derived) | taxonomy only | no | n/a (never authored) |
| replaces | retired | no | yes | 0 |
| delegates_to | retired | no | yes | 0 |
| in_tension_with | retired spelling | no | yes | 0 |

Probe (open-packs worktree): parse every `packs/**/*.graph.yaml` and `packs/**/drg/fragment.yaml` with PyYAML and
count `edges[].relation`. Result: 1,834 edges; suggests 34.8%, requires 27.6%, scope 17.9%, rejects 16.3%, all others
together 3.4%.

### F2. The central distinction: which relations carry semantics, and which only share the representation

"Carries semantics" below means: some code path branches on the relation and changes what is in force, what is
resolved, or what an answer contains. "Representation only" means: stored, endpoint-checked, served back on generic
edge reads, and nothing else. The judgement is for the **charter service** unless stated.

| Relation | Intended meaning | Contract | Service behaviour | Consumer behaviour (core Python) | Effect on closure / activation / resolution |
|---|---|---|---|---|---|
| **requires** | Hard dependency. | `Relation`; endpoints G/agent_profile/skill → G/asset/template; asset→asset; mission_type→action | Cascade relation; "hard" relation; transitive step of action context and profile governance walk; `mission_type → action` requires is the step link (`MergedRelations.isStepLink`) | Cascade; unbounded transitive walk in `resolve_context`; cycles refused at load | **Yes.** Transitive, unbounded, drives selection, context, and "hard reach" that suppresses a suggestion |
| **suggests** | Soft recommendation. | same; target may also be agent_profile | Cascade relation (followed at write time when cascading); layered BFS, the only relation an optional `depth` bounds; at read yields a *suggestion* for a not-selected target; never a "hard" reach | Cascade; bounded-depth walk in `resolve_context`; profile channel treats it as inert | **Yes.** Selection on cascade; depth-bounded context; suggestion annotation |
| **scope** | Target is in force within the source's scope (action or mission type). | `Relation`; mission_type/action → G/agent_profile | Cascade relation; one-hop entry step of the action-context walk; lineage pass-through relation; delegation candidates need a `scope` edge | Cascade; depth-1 entry of `resolve_context` | **Yes.** It is the entry point of every action-scoped answer |
| **refines** | Narrows the target without replacing it. | `Relation`; G → G | Cascade relation and "hard" relation. **No behaviour that differs from `requires`** was found: no narrowing, no merge, no precedence | Cascade only; not walked by `resolve_context` | **Activation only**, as a synonym of a hard dependency. The "narrowing" meaning is not computed anywhere [INFERENCE] |
| **instantiates** | An action produces a template. | `Relation`; action → template | Cascade relation and "hard" relation. Target kind `template` is not activatable, so the cascade cannot select it | Cascade only | **Weak.** Walked, but its target has no activation state [INFERENCE] |
| **vocabulary** | Links a node to the glossary that supplies its terms. | `Relation`; any graph-declarable kind → glossary_context/term | One-hop last step of the action-context and governance walks; not a cascade relation; also derived from glossary `see_also` (ADR-0064 d11 note) | Depth-1 step of `resolve_context`; core calls it "intended-but-dormant" | **Resolution only** (listing). No activation effect |
| **specializes_from** | Static lineage between agent profiles. | `Relation`; agent_profile → agent_profile; `LineageLink` read | Not a candidate: the cascade *passes through* each ancestor to what it `requires`/`scope`s, never puts the ancestor in force; drives the per-field inheritance fold of the effective profile; cycles refused (`specialization_cycle`) | Single-parent chain walk with union merge in `resolve_profile`; cycles refused at load | **Yes, two distinct effects:** activation pass-through and content derivation |
| **enhances** | Add to a target without replacing it. | `Relation`; step_enhancement → action; X → X | Cascade relation (enhancer → target only); enhancer is pruned at read unless a target is in force; **content effect exists for two source kinds only**: step enhancement (prompt fragments, add-only) and agent profile (field replacement, refused if it loses base content). For any other kind it is reported as `enhancedBy` and merges nothing | Not in the cascade; `merge_topology_artifact` implements a field-merge but has no production caller | **Yes for activation; content effect is kind-specific** |
| **overrides** | Full replacement of a same-kind target. | `Relation`; X → X, activatable | Not walked. At read hides its target (`overridden`) when the target is `open`; satisfies a requirement on the target (`satisfiedBy`); cycles refused (`override_cycle`) | Edge is emitted; core's read "applies no `overrides` edge" per DIV-222 (service's own account, not verified in core) | **Yes: resolution and requirement satisfaction** |
| **tension** | Two rules pull against each other. Authored, never derived. | `Relation`; G ↔ G; `EffectiveGraphEdge` carries `when`/`reason`/`reconciledBy` for this relation only; `getActivationTensions` | Not walked by anything. Projected when both sides are in force; produces `unreconciled_tension` findings that only warn | `in_tension_with` scanned over active URNs for findings | **Advisory only.** No effect on what is in force |
| **reconciles_tension** | From a reconciler to one side of a tension pair. | `Relation`; G → G | Read only by the tension projection: a pair is reconciled when one in-force artifact has this edge to **both** sides | Read by the tension scan with a different rule (see D4) | **Advisory only**, and only as a modifier of `tension` |
| **rejects** | Good guidance rejects an anti-pattern. | `Relation`; G → anti_pattern | **Representation only.** Endpoint-checked; no other read site in production code | Structural validation: target must be `anti_pattern`; an anti-pattern with no inbound `rejects` is an orphan error | **None** in the service; integrity rule only in core |
| **applies** | Disputed, see D2. | `Relation`; action → directive/tactic | **Representation only.** Endpoint-checked; no other read site | No traversal follows it; an architectural test forbids authoring one in shipped packs | **None**; zero authored edges |
| **implemented_by** | Guard → the asset that implements it. | `TaxonomyRelation` only | Derived from a guard field; refused if authored; "read by nothing until the contract set lands" (logical-model.md:415) | absent | **None today** |

Evidence for the service column: per-constant usage sites, obtained with
`for r in REQUIRES ... ; do grep -rIn "RelationType\.$r\b" --include=*.java service | grep -v /src/test/; done`
(charter worktree). `APPLIES`, `REJECTS` and `IMPLEMENTED_BY` appear only in `Relationship.java` (factory) and
`EndpointTable.java` [IMPL].

Summary of the distinction [INFERENCE from the table]:

- **Distinct, computed semantics (6):** `requires`, `suggests`, `scope`, `specializes_from`, `enhances`, `overrides`.
- **Distinct but advisory semantics (2, coupled):** `tension`, `reconciles_tension`.
- **Listing-only semantics (1):** `vocabulary`.
- **Walked, but indistinguishable from `requires` in effect (2):** `refines`, `instantiates`.
- **Stored and validated only (3):** `rejects`, `applies`, `implemented_by`.

### F3. Dependency closure: transitive, unbounded except for `suggests`, and policy is separate from mechanism

[DECISION] The cascade walks six relations forward, each in its declared direction: `requires, suggests, refines,
scope, instantiates, enhances` (charter ADR-0059 D2.1 with amendment A4 of 2026-11-06, Accepted). No depth limit by
default; an optional `depth` counts `suggests` hops only (amendment 2026-11-07).

[IMPL, charter service] `CascadeRules.CASCADE_RELATIONS` is exactly that set
(`service/activations/.../domain/CascadeRules.java:65-71`). `Reachability` is "the one traversal of the cascade": a
0-1 breadth-first search layered by `suggests` hops; state is keyed by *place* (pack, URN), so two packs holding one
URN are two nodes (`service/packs/.../application/Reachability.java:25-46`).

[INTENT] Rule W19: "A walk crosses exactly `Rc` ... No other relation (`overrides`, `rejects`, `vocabulary`,
`applies`, the tension edges, `implemented_by`, pack `depends_on`) is followed"
(charter `composition-and-activation-rules.md:841-845`, draft, marked Built).

[IMPL, charter service] A separate "hard relation" set exists in two places with the same definition, the cascade set
minus `suggests` and `enhances`: `ActionContextWalk.HARD_RELATIONS` (`ActionContextWalk.java:322-323`) and
`EffectiveSet.HARD_RELATIONS` (`EffectiveSet.java:257-264`). It decides whether a `suggests` target is shown as a
suggestion (not if a hard relation from an in-force artifact already reaches it).

[IMPL, charter service] The action-context walk is a *different* closure from the cascade: scope (1 hop) → requires
(transitive) → suggests (`depth` hops, from scoped artifacts only) → requires of the suggested (transitive) →
vocabulary (1 hop) (`ActionContextWalk.java:30-37`). It does not walk `refines` or `instantiates` as steps.

[IMPL, Python charter] core's cascade set is five relations, without `enhances`
(core `src/charter/activation/cascade.py:103-109`); core's `resolve_context` has the four steps scope / requires /
suggests / vocabulary (core `src/charter/offering/drg/query.py:217-232`).

[INFERENCE] There are therefore at least three different "closures" over the same edges, each selecting its own
relation subset: the write-time cascade (6 relations + lineage), the action-context listing (4 relations, staged),
and the profile governance walk (lineage, requires, suggests, requires-of-suggested, vocabulary;
`GovernanceWalk.java:71-79`). No single document states them side by side as one concept.

### F4. `enhances` and `overrides`: activation behaviour is uniform, content behaviour is not

[DECISION] A layer override (same id at a nearer level) replaces the whole artifact; no field is inherited. "A pack
adds to an artifact without replacing it through an explicit `enhances` edge." This is stated to differ from core's
field merge (charter ADR-0059 D3, Accepted).

[DECISION] `enhances` is "a relation like the others": walked from enhancer to target at write; at read an enhancer
is returned only when itself active; there is no automatic pull in either direction (ADR-0059 amendment A4).

[DECISION] Read side: "an artifact that `enhances` is in force only while a target of its enhancement is"; an
`overrides` edge hides its target at read as a layer override does; a required artifact is satisfied by itself or by
an in-force overrider, "never by an enhancement" (ADR-0059 amendment 2026-11-09; DIV-224, DIV-225).

[DECISION] Content semantics differ by kind:

- Step: add-only (`step_enhancement → action`), prompt fragments into named slots (ADR-0050 d22, ADR-0066, both
  Accepted). ADR-0050 d22 calls this "a mechanism of its own" distinct from the CRG `enhances` field-merge, yet it is
  expressed with the same `enhances` relation.
- Agent profile: "an enhancement replaces fields, and a replacement that loses content is refused"
  (`profile_enhancement_drops_field`); identity fields are never merged (ADR-0078 d5, Accepted).

[IMPL, charter service] `ProfileEnhancementMerge` and `EnhancementCompose`/`EffectivePromptQuery` implement those two.
I found no content merge for any other kind (directive, tactic, styleguide, toolguide, paradigm, procedure, skill),
although the endpoint table allows `enhances` X → X for every activatable X except mission_type and step_enhancement
(`EndpointTable.java:65-68`). For those kinds the only observable effect is the `enhancedBy` / `enhancements` listing
(rule E12, composition rules :1146-1151) and the activation rules. [UNCERTAIN] Whether a generic non-profile
field-merge is intended and unbuilt, or intentionally absent, is not stated; the logical model's table still
describes `enhances` generically as "Field-merge into a target artifact" (logical-model.md:409).

[IMPL, Python charter] core has `merge_topology_artifact(base, overlay, mode)` with ENHANCES = field merge preserving
steps and step I/O, OVERRIDES = full replace (core `org_pack_loader.py:1031-1068`). Its only non-definition
references are a test and `tests/architectural/dead_symbol_allowlist.yaml`
(probe: `grep -rln merge_topology_artifact .` in core). So in core the edge-driven merge has no production caller
[IMPL]; core's actual layering is the same-id field merge of core ADR `2026-05-16-1` (Accepted).

[CONSUMER] In authored packs: zero `overrides` edges; five `enhances` edges, all step enhancements in `spdd`.
The profile field-merge and every X → X `enhances`/`overrides` path has no authored instance in open-packs at this
revision.

### F5. `specializes_from`: one edge, two effects, and two different derivation algorithms

[DECISION] The cascade passes through a profile's parents to what each `requires` or `scope`s, and only those two
relations, up the whole chain; no ancestor is put in force (ADR-0059 D2.4; invariant I12).

[IMPL, charter service] `ReachRequest` builds the lineage as `(SPECIALIZES_FROM, {REQUIRES, SCOPE})`
(`ReachRequest.java:60`). Note the asymmetry: an ancestor's `suggests`, `refines`, `instantiates` and `enhances` are
*not* inherited by the cascade.

[DECISION + IMPL] Content derivation: a chain folded root to leaf by per-field **replacement**; a field the descendant
leaves absent is inherited from the nearest ancestor that declares it; identity fields are never inherited; a profile
"with several parents" is anticipated (ADR-0078 ruling D6; `ProfileInheritance.java:9-19`). Depth in `LineageLink` is
"the length of the longest in-force specializes_from path" [CONTRACT] (`LineageLink.yaml`).

[IMPL, Python charter] core's `resolve_profile` walks a **single-parent** chain ("at most one lineage parent; if
several edges are present the first by sorted target id is returned") and builds the result with a **union merge**
for list fields, then applies the leaf's `excluding` (core `agent_profiles/repository.py:754-761, 933-978`). The
docstring of the same function says "scalar/list fields: child replaces parent" while the code comment says "union
merge for list-type fields" — an internal inconsistency in core, reported as found.

[CONSUMER] Seven authored `specializes_from` edges, all in language packs (drupal, go, java, javascript ×2, python,
rust).

[INFERENCE] `specializes_from` is the only relation whose meaning is "derive content of the source from the target".
`enhances` is its mirror ("derive content of the target from the source") for profiles and steps.

### F6. Tension is a second, parallel graph that never affects what is in force

[DECISION] A tension is a relationship in a pair class of its own; identity is the unordered pair **and** pair class;
it is bidirectional; it is stored with the side its pack owns as source, else the smaller bare URN; reads answer it in
canonical order (ADR-0045 d1, Accepted).

[DECISION] "The governance walk, the activation cascade and the closure-reach rules do not follow `tension`"
(ADR-0045 d13). A finding "never refuses a write or a read, and no activation write carries it as a warning"
(ADR-0045 d11).

[DECISION] Tension is "authored, never derived from the value impacts of either rule" (ADR-0028 d2).

[CONTRACT] `EffectiveGraphEdge` uses if/then/else so that only a `tension` edge carries `when`, `reason` and
`reconciledBy` (`EffectiveGraphEdge.yaml`). `GovernanceEdgeWords` separately exposes `when`/`reason` for edges the
profile governance walk reached. For all other edges on the effective graph the authored `when` and `reason` are not
served.

[CONSUMER] Six authored tensions and six `reconciles_tension` edges, all in `foundation` (e.g.
`directive:DIRECTIVE_024 ↔ directive:DIRECTIVE_025`, open-packs `packs/foundation/directive.graph.yaml:135-138`).

### F7. Relationship identity and directionality

[DECISION] At most one **structural** relationship per unordered `{from, to}` pair, stored with its direction; beside
it at most one `tension`. This is called "a deliberate normalization, not a claim that a reverse edge holds no
information" with a binding revisit trigger (ADR-0027 d1, d4; ADR-0028 d3; ADR-0045 d1).

[DECISION] The collapse is to be realized by upstream normalization in open-packs; the service "does not silently
drop a second edge on read" (ADR-0027 d2).

[DECISION] The reverse discovery behaviour ("you activated B, would you like A?") is not a stored relationship; it is
to be computed by reverse reachability over `requires` and is out of scope (ADR-0027 d3). I found no implementation
of it. [UNCERTAIN: not searched exhaustively.]

[CONSUMER] Probe over every graph document in open-packs: 1,834 distinct (pack, unordered pair) keys, **0** with more
than one edge. The multigraph pair ADR-0027 cites (`tactic:tracker-backlog-iterative-deepening` /
`procedure:tracker-organisation-workflow`) no longer occurs as a double edge. The probe is intra-pack; cross-pack
pairs were not checked.

[CONTRACT] `putPackRelationship` is "idempotent on its slot: the unordered {from, to} pair and its pair class ...
Re-registering a slot, in either orientation, replaces it" (`packs_packId_relationships.yaml`). So a write of
`B requires A` silently replaces an existing `A suggests B`.

[IMPL] Directionality lives on the type, not the edge (`RelationType.directionality()`); only `tension` is
bidirectional. ADR-0025 d2's `Propagation` strategy on the enum is **not built**: "`propagation()` is deferred ...
this type ships only `directionality()` and `token()`" (`RelationType.java:18-19`). Consumers switch on the relation
via explicit sets instead, the condition ADR-0025 d2 said it existed to remove.

### F8. Cycle handling differs per relation

| Relation | charter service | core Python |
|---|---|---|
| requires | No refusal found; every walk is visited-guarded (rule I13). A 2-cycle is inexpressible because of pair identity (ADR-0025 consequences); longer cycles are allowed. A `requires-cycle` walk case exists in the conformance corpus (divergence-register.md:107) | Refused at load (`validator.py:333-344`; `query.py:368`) |
| specializes_from | Refused: `specialization_cycle` (`RelationRules.java:219-226`) | Refused at load (`validator.py:112-123`); also a runtime `ValueError` in `resolve_profile` |
| enhances | Refused at registration: `enhances_cycle`, including an enhancer whose chain never reaches a non-enhancer ("ungrounded") | No rule found |
| overrides | Refused: `override_cycle`, but **only when reachable from the candidates or the required floor**; "a cycle that no member reaches is not judged" (rule C28) | Service's register says core applies no `overrides` edge (DIV-222) |
| suggests, scope, refines, instantiates | Visited guard only | "benign under BFS-with-visited-set" (`query.py:369-370`) |
| pack `depends_on` / `parent_pack` | Refused: `pack_dependency_cycle` (not an artifact edge) | not examined |

[IMPL] Solving what is in force is a stratified fixed point (candidates, overrides, requirement, enhancers), and one
shape has "no stable value" and refuses with `500 pack_unreadable` (`override_unstable`, DIV-223; rule E7).

### F9. Conflict resolution on edges

[DECISION] Edges follow the layer override: an edge that starts at an overridden id is dropped with the artifact it
came from; an edge that ends there is re-pointed to the winner (ADR-0059 D3).

[DECISION] Sibling conflict (two packs at one level holding one id) is settled only by the distribution pack's
descriptor `overrides` entry `{artifact, member}` in `pack.yaml`. That is pack-descriptor data, **not** the CRG
`overrides` relation, though it shares the word (composition rules :104, :256-257; DIV-218/219).

[DECISION] Two tensions on one pair from different packs collapse to one; the first in merge order keeps its `when`
and `reason` (ADR-0045 d8). Within one pack a duplicate refuses the pack (d6).

[DECISION] `enhances(E,T)` together with `overrides(E,T)` on one pair is refused (`conflicting_relations`); given
one-structural-edge-per-pair this can only arise across graph documents or packs (composition rules :468).

### F10. Provenance of nodes and edges

[DECISION] An edge is authored only in a pack's graph documents (`*.graph.yaml`, `registered.graph.yaml`,
`drg/fragment.yaml`); no artifact field mints one (ADR-0064 d1, Accepted). `implemented_by` and the glossary
`see_also` → `vocabulary` are the derived exceptions (d7, d11).

[CONTRACT] In the pack schema a **node** carries `label`, `provenance`, `tags`; an **edge** carries only
`source, target, relation, when, reason` with `additionalProperties: false` — no provenance field
(`graph-shard.schema.json` `$defs/DRGEdge`, `DRGNode`). [IMPL, Python charter] core's `DRGEdge` does have a
`provenance` field (core `drg/models.py:409-412`). So an edge with provenance that core can load is not valid
against the charter pack schema. [INFERENCE] In the service, edge provenance is positional: the pack that writes it
(`ComposedRelations.Edge.writer`, `MergedRelations.PlacedEdge.holder`).

[DECISION] Several reference-shaped fields are explicitly *not* relationships and mint no edge: agent-profile
`directive-references` etc., skill `enhances`/`overrides` (install data), pack `depends_on`, `activated_*`, substep
`delegates_to`, per-value `impacts` (ADR-0064 d11). Note: the words `enhances`, `overrides` and `delegates_to` each
exist both as (or formerly as) a CRG relation and as a non-edge data field.

### F11. "Applicability" has no single home

[INFERENCE] Four separate mechanisms answer "where does this artifact apply":

1. `scope` edges (action or mission type → artifact) [CONTRACT, IMPL].
2. `applies` relation (action → directive/tactic) — in the catalogue, never authored, never read [IMPL].
3. `applies_to_languages` — artifact data plus a language filter; not an edge [CONTRACT `AgentProfile.yaml:178`].
4. `appliesThrough` (`action | mission_type | project`) — a derived member of the effective action context saying
   which part of the ownership rule listed an artifact [CONTRACT `EffectiveContextArtifact.yaml:112-117`].

Also an edge-level `when` condition exists on every edge, but is served only for tensions and for
profile-governance/suggestion entries (F6).

---

## 3. Discrepancies

| # | Topic | Side A | Side B | Class |
|---|---|---|---|---|
| D1 | Relation vocabulary | Service/contract: `tension`; `replaces`, `delegates_to`, `impacts` retired (ADR-0077 d6) | Core: `in_tension_with`, `replaces`, `delegates_to` still members; service notes "core still writes the old spelling" (DIV-615) | contract vs consumer |
| D2 | Meaning of `applies` | Charter: "An action applies a directive or tactic", endpoints action → directive/tactic (logical-model.md:402; `EndpointTable.java:55`) | Core `RELATION_DESCRIPTIONS`: "the edge from an agent profile to the concrete procedure or tactic that profile executes" (core `models.py:181-183`); core's own class docstring says "an action applies a directive/tactic" (`models.py:104`) | intent vs consumer; also internal to core |
| D3 | Cascade set | Service: six relations incl. `enhances` (DIV-207) | Core: five, no `enhances` (`cascade.py:103-109`) | service vs consumer (registered divergence) |
| D4 | What reconciles a tension | Service: **one** in-force artifact with `reconciles_tension` to **both** sides (ADR-0045 d8; `TensionsInForce.java:219-227`) | Core: each side merely needs *some* active reconciler edge; two different reconcilers, one per side, clear the finding (`consistency_check.py:1321-1367`, "the same side being bridged by two different active reconcilers is equivalent") . DIV-617 describes core differently ("an arbiter, named in `tension_arbiters`") | service vs consumer; register vs observed core code |
| D5 | Layer merge grain | Service: whole-artifact replacement (ADR-0059 D3) | Core: field-level merge with collision warnings (core ADR 2026-05-16-1, Accepted) | historical decision vs newer decision (registered) |
| D6 | `enhances` meaning | Glossary and logical model: generic "field-merge" for an overlay on a built-in | ADR-0053 d22/ADR-0066: add-only for steps; ADR-0078 d5: replace-fields-but-never-lose-content for profiles; no behaviour for other kinds in the service | intent vs decision vs implementation |
| D7 | `specializes_from` derivation | Service: per-field replacement, multi-parent anticipated, longest-path depth | Core: single parent, union merge of lists, `excluding` applied at leaf | service vs consumer |
| D8 | `requires` cycles | Core refuses at load | Service allows (visited guard); corpus has a `requires-cycle` case | service vs consumer |
| D9 | Edge provenance | Core `DRGEdge.provenance` field | Charter pack schema forbids extra edge keys | contract vs consumer |
| D10 | `Propagation` on `RelationType` | ADR-0025 d2 (Accepted): behaviour-carrying enum, "no consumer switches on the relation" | Code: deferred; consumers use explicit relation sets | decision vs implementation (acknowledged in the code comment) |
| D11 | Stale "Unclear" note | composition rules :846-849 say the logical model and resolution model still carry the superseded `enhances` pull | logical-model.md:417 at this revision already says "there is no read-time pull" | doc vs doc (minor) |
| D12 | Glossary entries for `enhances`/`overrides` | cite core's `RELATION_DESCRIPTIONS` as "Canonical source" and say the edges originate only from org/project tiers | ADR-0015 makes the charter repo canonical for structure (title only read); `spdd`, a named pack, authors `enhances` | intent vs intent [UNCERTAIN: pack level of `spdd` not checked] |

---

## 4. Limitations and ambiguities

- [UNCERTAIN] "Representation only" for `rejects`/`applies` rests on grep of `RelationType.<X>` in production Java.
  A consumer that compares the token string, or generic code that treats every edge alike (reference reads, inbound
  reference blocking on removal, the effective graph projection), still touches them. Those generic paths give them
  *edge* behaviour, not *relation-specific* behaviour.
- [UNCERTAIN] I did not confirm that non-profile, non-step `enhances` has no content effect by running the service;
  the claim is from code search for merge classes.
- [UNCERTAIN] `refines` "indistinguishable from `requires`" is about computed effect. Its endpoint table differs
  (G → G only), and its documented meaning differs.
- The three design pages most relied on (`logical-model`, `composition-and-activation-rules`, `resolution-model`) are
  all `doc_status: draft`. The ADRs are Accepted. Where they disagree I reported both.
- `supports` appears in the conceptual model (active) and glossary as a relationship; the logical model lists it as
  "candidate, undecided ... not a relation of the model". It is in no enum.
- The retired `impacts` signed edge and its replacement, the per-value `impacts` list, are "candidate, undecided" in
  representation (logical-model.md:432-434); not explored further.

---

## 5. Evidence relevant to Wayfinder design sessions

- [INFERENCE] The catalogue mixes at least five different *kinds of statement* under one edge shape: dependency
  (`requires`, `suggests`), placement/applicability (`scope`, `applies`, `instantiates`, `vocabulary`), derivation
  (`specializes_from`, `enhances`, `overrides`), judgement between rules (`tension`, `reconciles_tension`,
  `rejects`), and implementation binding (`implemented_by`). Only the first and third groups change what is in force
  or what content resolves.
- [DECISION] The charter already separates tension into its own pair class with its own identity rule (ADR-0045 d1),
  which is evidence that "one graph, one identity rule" did not hold once a symmetric relation was minted.
- [DECISION] ADR-0027 states its own revisit trigger and records that `suggests` reverse edges carry "selective
  authorial information" that the collapse loses.
- [CONSUMER] Authored reality at this revision: five relations (`suggests`, `requires`, `scope`, `rejects`, and far
  behind `refines`) make up about 98% of edges; `overrides` and `applies` have zero; `enhances` exists only as step
  enhancement. Much of the documented semantics (profile field-merge, override hiding, override cycles, unstable
  answers) is exercised only by charter's own example packs and tests, not by shipped pack content.
- wayfinder@0c1b32965 contains no statement about CRG relations (keyword grep of `docs/`); composer@d40a8bac2 has no
  code that reads relation tokens (keyword grep of `server/`). [CONSUMER, by absence; greps only]
- quickstart@141d273c7 uses `specializes_from` (97 occurrences) and `handoff_to` (9) and none of the other relation
  names I searched (`in_tension_with`, `opposed_by`, `delegates_to`): lineage and handoff are the historically oldest
  relations. [INFERENCE from grep counts; files not read]

---

## 6. Questions requiring Architect judgement

1. Are `refines` and `instantiates` meant to have computed meaning beyond "walk it like `requires`"? Today nothing
   narrows on `refines`, and an `instantiates` target cannot be activated.
2. Is `applies` an action → rule relation (charter) or a profile → workflow relation (core's description)? It has no
   authored edge and no reader on either side.
3. Is `rejects` intended to stay a pure annotation in the service, or should it carry the integrity rules core has
   (target kind, orphan anti-pattern) or any read-time meaning?
4. Is a generic `enhances` content merge intended for guidance kinds, or is `enhances` deliberately content-bearing
   only for steps and profiles? The endpoint table admits the edge for kinds where it currently merges nothing.
5. Step enhancement (add-only) and profile enhancement (replace without loss) share one relation name with two merge
   rules, and ADR-0050 d22 calls the former "a mechanism of its own". Is one relation intended?
6. Which reconciliation rule is intended: one reconciler reaching both sides (service) or each side reached by any
   reconciler (core code)?
7. Is the lineage pass-through deliberately limited to an ancestor's `requires` and `scope` (not its `suggests`)?
8. Should a `requires` cycle be refused (core) or tolerated (service)?
9. `putPackRelationship` replaces the slot in either orientation and across structural relation types. Is silent
   replacement of, say, `suggests` by a reversed `requires` intended?
10. Should edges carry explicit provenance (core field) or only positional provenance (service)?
11. The words `overrides`, `enhances`, `delegates_to` and `impacts` each name both a (current or former) relation and
    a non-edge data field. Is that vocabulary overlap accepted?

---

## 7. Not verified / could not inspect

- The Java service was not run; no endpoint behaviour was observed live. All service behaviour is from source and
  javadoc.
- Core's claimed behaviours in the charter divergence register (e.g. DIV-222 "core's read applies no `overrides`
  edge", DIV-617 "tension_arbiters") were not traced in core beyond what is cited above.
- Core's seam to the service (`charter.offering.api`) and whether any core read of relations already routes to the
  Java service: not examined.
- `PackGraph`, `GraphProjection`, `EdgeIndex`, `ClosureView` bodies: only grep-level reading.
- ADR-0018 (action context), ADR-0024, ADR-0036, ADR-0048, ADR-0054, ADR-0066, ADR-0077, ADR-0082: headers or
  single decisions only.
- Conformance fixtures under `docs/conformance` and `tests/scenarios`: not opened beyond the divergence register.
- Cross-pack duplicate pairs in open-packs; the pack level of `spdd`; whether `packs/built-in` (which holds no graph
  document of its own and only `depends_on` other packs) changes any count above.
- spec-kitty-events: no relation tokens found by grep; not otherwise read.
- quickstart: grep counts only.
