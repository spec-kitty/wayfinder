---
title: "R7: Lexicons and organisational knowledge"
description: Historical research report on glossary contexts, terms, contextual meaning and how vocabulary reaches a participant in the existing Charter ecosystem.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 8
  label: "R7 Lexicons and knowledge"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R7 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R7: Lexicons and organisational knowledge

Operation Rosetta, researcher R7. Read-only reconnaissance. Research evidence, not architecture.

Repo shorthand: **charter** = spec-kitty-charter@acb4b140b, **packs** = spec-kitty-open-packs@f608be11b,
**core** = spec-kitty@5b8f2318c, **wayfinder** = wayfinder@0c1b32965, **quickstart** = quickstart@141d273c7.
"CRG" is the Charter Reference Graph; code and schemas still say "DRG" (legacy naming).

## 1. Scope and revisions inspected

Read in full or in the cited ranges:

- charter: `docs/adr/0049-glossary-contexts-and-terms.md` (all), `docs/adr/0029-charter-glossary-is-owned-here.md`
  (all), `docs/adr/0076-the-activation-vocabulary-reads-and-projections.md` (all), `docs/adr/0018-*` (lines 153-172,
  408-416, 460-468), `docs/adr/0050-*` (decision 26 only), `docs/architecture/logical-model.md` (350-410, 685-716),
  `docs/architecture/resolution-model.md` (100-140), `docs/architecture/composition-and-activation-rules.md`
  (1220-1235), `docs/architecture/descriptors.md` (355-368), `docs/architecture/pack-schemas/glossary.md` (50-110),
  `docs/context/conceptual-model.md` (155-172), `docs/glossary/README.md`, `docs/glossary/charter/README.md` (entries
  "Glossary context", "Glossary Vocabulary", "Term (glossary)", "Rules and resources"),
  `docs/conformance/divergence-register.md` (DIV-106 row), `site/.contextive/definitions.yaml` (head, parsed),
  `contracts/packs/schemas/glossary.schema.json` (all), `contracts/packs/schemas/graph-shard.schema.json` (40-80),
  `contracts/packs/file-kinds.yaml` (grep), `contracts/charter/openapi.yaml` (path grep),
  `contracts/charter/examples/VocabularyTermList.two-contexts.yaml`, `TabooList.shared-word.yaml`; service Java:
  `kernel/.../RelationType.java`, `kinds/VocabularyTarget.java`, `kinds/GraphAuthored.java`,
  `artifacts-edge/.../ContextsInForce.java`, `packs/.../ActionContextWalk.java` (grep), `packs/domain/GlossaryContext.java` (grep).
- packs: all four `packs/*/glossaries/*.glossary.yaml` (parsed with a script), `packs/foundation/glossary.graph.yaml`,
  `packs/writing/agent_profile.graph.yaml` (55-70), grep of every `*.yaml` under `packs/` for `vocabulary`, `term:`.
- core: `src/glossary/` (`scope.py` 1-80, `models.py` 1-140, `resolution.py`, `conflict.py` 18-68, `chokepoint.py`
  30-215, `drg_builder.py` 255-300), `src/charter/offering/glossary_packs/models.py` (1-60),
  `src/charter/activation/context_renderers/{artifact_bodies,delivery_table}.py` (cited ranges),
  `src/charter/offering/drg/models.py` (grep), `docs/context/contextive-glossaries.md` (1-60),
  `docs/context/glossary-conventions.md` (1-50), `docs/context/orchestration.md` (grep).
- wayfinder: `docs/architecture/domain-language.md` (190-205 and grep), `docs/context/glossary.md` (size and status only).
- quickstart: `doctrine/GLOSSARY.md` (1-30), `doctrine/approaches/living-glossary-practice.md` (grep), `.contextive/` (listing).
- pack-composer: grep only (file list); not read.

## 2. Findings, by architectural significance

### F1. The intended unit of vocabulary is a bounded context, not an enterprise glossary

- **[DECISION]** ADR-0049 (Accepted 2026-11-02, amended by ADR-0053, ADR-0074, ADR-0076) renames the kind
  `glossary_pack` to `glossary`. Its artifact is a **glossary context**: "a ubiquitous-language bounded context"
  (charter `docs/adr/0049-…md:86-87`). The model is deliberately close to Contextive's: a context has a name, a
  description that plays the role of the "domain vision statement", and terms (`:76-78`, `:96`).
- **[DECISION]** "Two glossary contexts may define the same name. A name shared by two glossary contexts is two terms,
  and is no conflict." (ADR-0049 decision 12, `:159`). "Only a clash on the same `term:` URN is a conflict"
  (decision 13, `:160`). ADR-0049's stated consequence: "Packs can bring their own bounded contexts without fighting
  over common words" (`:198`).
- **[DECISION]** A term is an item inside a context, never an artifact of its own. "A term is meaningless outside its
  context" is the stated reason for rejecting terms-as-artifacts (`:101`, `:253-256`).
- **[CONTRACT]** `contracts/packs/schemas/glossary.schema.json` (closed at every level): context = `schema_version`,
  `id`, `name`, `description`, optional `tags`, optional `applies_to {paths, languages, stacks}`, `terms[]` (min 1).
  Term = `id`, `name`, `definition`, `status` (`draft|active|deprecated`), optional `examples`, `aliases`, `avoid`,
  `see_also` (lines 48-104, 106-155).
- **[INFERENCE]** The model does not force one canonical enterprise glossary. It permits any number of contexts, in any
  number of packs, with overlapping names. "proof" in an editorial context and "proof" in a legal context would be
  `term:editorial/proof` and `term:legal/proof`: two terms, both in force, no conflict raised.

### F2. Addressing: the term URN carries its context structurally; the pack is not part of the bare URN

- **[DECISION]** A term's URN is `term:<context-id>/<term-id>`, "so its link to its context is structural"; the
  context's URN is `glossary_context:<id>` (ADR-0049 decision 4 as amended by ADR-0053 decision 13, `:123-130`).
  The kind token (`glossary`) and the node token (`glossary_context`) differ on purpose.
- **[CONTRACT]** `contracts/packs/file-kinds.yaml:113-114,134,153,189-190`: node kinds `glossary_context` and `term`;
  artifact kind `glossary`; directory `glossaries/`; file rule `**/*.glossary.yaml`. The old
  `**/*.glossary-pack.yaml` is refused by name (`:351-355`).
- **[DECISION]** Context identity is the context id, not `(pack, id)`. A context "overrides across levels whole, as
  every artifact does" (project over org over built-in). Two copies of one context id at the same level are a sibling
  conflict, refused `pack_sibling_conflict` unless settled. "Terms are not merged across copies of a context."
  (ADR-0076 decisions 1-2, `:65-75`; Accepted 2026-11-14.)
- **[INFERENCE]** Consequence for an organisation with several domains: two packs that independently pick the same
  context id (say `glossary`) do not get two contexts. Across levels one silently replaces the other whole (reported as
  `overridden` by the effective reads, no glossary-specific warning: ADR-0076 decision 2); at one level the composition
  is refused. Distinct meaning requires distinct context ids. Context ids are the only namespace.

### F3. How vocabulary is authored, distributed, composed and activated

| Stage | What the evidence shows | Tag and reference |
|---|---|---|
| Authored | One YAML file per context, `glossaries/<context-id>.glossary.yaml`, inside a Charter Pack | [DECISION] ADR-0049 d6, ADR-0053 d11; [CONTRACT] glossary.schema.json |
| Sole source | "The pack glossary is the only authored source of vocabulary"; Contextive files and gate banned-lists become projections | [DECISION] ADR-0049 d15 (`:173-178`) |
| Distributed | With the pack, like any artifact. Scope "comes from the pack level (built-in, org, project)"; core's four hardcoded scopes are retired; `mission_local` "stays a runtime concern on the Mission instance; it is not a charter scope" | [DECISION] ADR-0049 d11 (`:157-158`) |
| Composed | Whole-context override across levels; sibling conflict at one level; no per-term merge. "A project that wants to add one term to a built-in context copies the whole context" (named as a negative consequence; per-term merge "may be asked for later") | [DECISION] ADR-0076 d1, `:140`, `:146-147` |
| Activated | `glossary` is an activatable kind: presets select glossary contexts (`preset.schema.json:125`); an activation holds each context as `active`, `inactive` or `excluded` | [CONTRACT] preset.schema.json; [DECISION] ADR-0076 context `:55-56` |
| In force | "A term is in force exactly when the winning copy of its context is in force and holds it. A term has no state of its own." Every status is served (draft and deprecated included); the client filters | [DECISION] ADR-0076 d2-d3 |
| Read | Pack reads `/packs/{packId}/artifacts/glossary[/{contextId}[/terms/{termId}]]`; activation twins; activation-wide `/activations/{id}/vocabulary/{terms,contextive,taboos}` | [CONTRACT] `contracts/charter/openapi.yaml:190-194,252-256,268-272` |
| Built | Service classes exist for all of this (`VocabularyReads`, `ContextsInForce`, `ContextiveProjection`, `TabooProjection`, `packs/domain/GlossaryContext.java`). logical-model.md says "**Built** in the service (#106)" | [IMPL] Charter service (code read, not run); [INTENT] logical-model.md:358 |

Shipped content at the pinned revision (probe: the Python snippet in section 7's appendix):

| Pack | Context id | Terms | Status mix | `aliases` | `avoid` | `see_also` | `examples` | `applies_to` / `tags` |
|---|---|---|---|---|---|---|---|---|
| foundation | `spec-kitty-core` | 302 | 230 active, 54 draft, 18 deprecated | 5 | 15 | 135 | 0 | none |
| internal | `spk-internal-glossary` | 91 | 75 / 14 / 2 | 0 | 2 | 58 | 0 | none |
| qa | `qa-glossary` | 19 | all active | 0 | 0 | 0 | 0 | none |
| event-driven | `evd-glossary` | 13 | all active | 0 | 0 | 0 | 0 | none |

- **[IMPL]** (pack content) Exactly one surface name is defined by two shipped contexts: `replay`, in
  `spec-kitty-core` and in `evd-glossary`. This is a live instance of decision 12. No shipped context uses
  `applies_to`, `tags` or `examples`. Each pack ships exactly one context; no pack ships several contexts for several
  sub-domains.
- **[INFERENCE]** The multi-context capability is decided and contracted, but shipped packs exercise it only in the
  "one context per pack" form. Shipped usage is not evidence about how several overlapping contexts inside one
  organisation behave in practice.

### F4. Contextual meaning, conflicts, synonyms and specialisation: what is and is not represented

| Concern | Charter model (intended / contracted) | Legacy core model (`src/glossary`) |
|---|---|---|
| Same word, different meaning in different domains | Two terms in two contexts; no conflict; both served with `contextId`, `packId`, `level` ([DECISION] ADR-0049 d12; [CONTRACT] ADR-0076 d5 and `VocabularyTermList.two-contexts.yaml`) | `TermSurface` with several `TermSense`s across four fixed scopes; 2+ active senses is an `AMBIGUOUS` conflict ([IMPL] core `models.py:12-58`, `conflict.py:52-55`) |
| Same context, two definitions (true conflict) | Only between two copies of one context id: override across levels, refusal at one level ([DECISION] ADR-0076 d1) | Scope precedence order `mission_local → team_domain → audience_domain → spec_kitty_core` ([IMPL] `scope.py:30-36`) |
| Synonyms accepted | `aliases` on the term ([CONTRACT] schema `:68-71`) | `aliases` carried, "inert (unwired)" in the pack model ([IMPL] `glossary_packs/models.py:9-11`) |
| Synonyms banned | `avoid` on the term, "the one source of taboos"; projected as the taboo list, one entry per avoided word per term; "A word avoided by two terms appears twice: the list states facts and leaves the gate to decide" ([DECISION] ADR-0076 d7) | `synonyms_to_avoid`, `banned_synonyms` |
| Cross-reference between terms | `see_also`, a pack-qualifiable term reference; each entry derives a `vocabulary` edge from its context ([DECISION] ADR-0049 d3 ruling 2026-11-14) | `see_also` strings |
| Typed relation between terms (broader/narrower, specialises, same-as, translation, conflicts-with) | **Absent.** Term fields are closed; `see_also` is untyped; a `term:` URN "is an edge endpoint only as the target of a vocabulary edge" ([CONTRACT] graph-shard.schema.json:54-70), so no edge can start at a term | Absent |
| Specialisation of a context (org context refines a built-in context) | Whole override only. `refines` connects guidance kinds only (G → G; logical-model.md relations table). `enhances` is "X → X for every activatable X except mission_type and step_enhancement" in the same table, which by its wording would include `glossary` | n/a |
| Provenance of a definition | `provenance`, `confidence`, `introduced_in_mission` are **dropped** from the shape; provenance "is the pack's history, which the pack's own version and repository hold" ([DECISION] ADR-0049 d5). Reads carry `packId` and `level` of the winning copy ([DECISION] ADR-0076 d5) | Per-sense `Provenance(actor_id, timestamp, source)` and `confidence` ([IMPL] `models.py:32-51`) |
| Where a context applies | `applies_to` is **advisory**: "does not filter what is in force" ([DECISION] ADR-0049 d14, ADR-0053 d12) | Fixed scope enum |

- **[UNCERTAIN]** Whether `enhances` between two glossary contexts is actually accepted and what a field-merge of
  `terms[]` would mean. ADR-0076 says a per-term merge "can be added as an `enhances`-style rule" later (`:146-147`),
  which reads as "not available now", while the logical-model relation table's wording would admit it. I did not
  resolve this against `EndpointTable.java` or `GET /offering/kinds`. This is a documented ambiguity, reported as such.
- **[INFERENCE]** Ambiguity detection changes character between the two models. Legacy core treats two active senses
  of one surface as a conflict to clarify. The Charter model declares that state normal and raises nothing. No
  Charter-side decision I read says how a participant who meets the bare word "proof" is told which context applies.
  ADR-0049 d17 keeps core's terminology check (`chokepoint`, `strictness`, `conflict`) "as a consumer" and retires
  the learning and clarification pipeline "subject to a census of what is live".

### F5. Relation to other Charter artifacts: one relation, `vocabulary`, into the glossary only

- **[DECISION]** The CRG relation `vocabulary` "targets `glossary` and `term`" (ADR-0049 d4). The logical model's
  relation table gives "any kind authored in graphs → the glossary kind" (charter `logical-model.md:405`).
  "Mission types and steps link to the terms they rely on through `term:` URNs" (ADR-0049 d4; ADR-0050 d26, which sits
  under the heading "Lower-impact items (recommended defaults from the notes, pending ruling)", `0050…md:363-368`).
- **[CONTRACT]** A term is never declared as a node and may only be an edge target of `vocabulary`
  (graph-shard.schema.json:52-72; `descriptors.md:363-365`).
- **[IMPL]** Service kernel: `RelationType.VOCABULARY` is directed; `VocabularyTarget` permits exactly
  `GlossaryContext` and `Term`.
- **[CONTRACT]** I found no field in the directive, tactic, procedure, paradigm, agent-profile, mission-type,
  mission-step-prompt or prompt-fragment schemas that references a term or a context (probe: `grep -n "term:\|glossary"`
  over those schemas returned only `styleguide.schema.json:57`, a `glossary` value of the styleguide **scope** enum, and
  policy/preset activation fields). The only link mechanism is a graph edge.
- **[IMPL]** (pack content) Across all of `packs/`, exactly **one** authored `vocabulary` edge exists:
  `agent_profile:lexical-larry → foundation::glossary_context:spec-kitty-core`
  (packs `packs/writing/agent_profile.graph.yaml:64-67`). No edge targets a `term:` URN. No directive, tactic,
  procedure, mission type or action has a `vocabulary` edge. Probe:
  `grep -rn "relation: vocabulary" --include=*.yaml packs/`.
- **[IMPL]** (pack content) Guidance refers to the glossary in prose instead. Example: directive 031 says "Domain terms
  must be consistent with the context glossary" (packs `packs/foundation/directives/031-context-aware-design.directive.yaml:11`),
  with no machine link to any context.
- **[INFERENCE]** The graph can say "this artifact relies on that vocabulary". It cannot say "this directive governs
  work in that domain" via a glossary context, nor "this context belongs to that mission type", except through the
  same single edge read backwards. A glossary context is a leaf of the graph: edges go in, and the only edges out are
  the `see_also`-derived `vocabulary` edges to terms.

### F6. Reaching participants at the point of work: three channels, no decided prompt injection

1. **Action context (service).** **[DECISION]** ADR-0018 (Accepted, amended) defines the walk's step 5:
   "`vocabulary`, one hop from everything the first four steps list" (charter `resolution-model.md:129`). The selection
   basis is therefore graph reachability from the action: a context or term is listed only if some artifact the
   action's walk lists has a `vocabulary` edge to it. **But** "Vocabulary targets are entries with relation
   `vocabulary`. Core computes the same set and discards it. The seam drops these entries from delivery (DIV-106)"
   (ADR-0018 `:166-167`, and "Requests to core … Drop `vocabulary` entries from delivery", `:465`). The divergence
   register still carries DIV-106 with that wording.
2. **Activation-wide vocabulary reads (service).** **[DECISION]** ADR-0076 d4-d7: all terms of all contexts in force,
   plus a Contextive YAML and a taboo list. Selection basis: activation only. Not filtered by action, mission type,
   role, path or `applies_to`. Named consumers are "a terminology gate and an editor plug-in" (ADR-0076 `:131`), i.e.
   a checker and a human's IDE, not an agent prompt.
3. **Effective profile (service).** **[IMPL]** `profiles-edge/.../GovernanceEntry.java:44-45`: a profile's governance
   entry follows "one hop of vocabulary from the profile and from everything the earlier steps list". With the one
   shipped edge, this is the only path by which shipped vocabulary is attached to a participant, and only for the
   profile `lexical-larry`.

- **[CONSUMER]** Core today (Python charter, `glossary_pack` shape) does deliver glossaries into action context, in
  contradiction of the ADR-0018 request to drop them: `delivery_table.py:109-112` flips `NodeKind.GLOSSARY_PACK` into
  a `glossary_packs` slot, "activation-gated", for a pack "activated and graph-reachable". The rendering is term
  **names only**, "**never** its `definition` (NFR-001 token budget)", plus a fetch pointer
  `--include glossary-pack:<id>` with the when-clause "encounter one of these terms"
  (`artifact_bodies.py:61-87`, `:38`).
- **[CONSUMER]** Probe on a live core checkout (`/home/user/spec-kitty` at f6b0050689, **not** the pinned revision;
  CLI 4.0.0rc9): `spec-kitty charter context --action implement | grep -ci glossar` → `0`, same for `review` and
  `specify`. `spec-kitty charter context --include glossary-pack:spec-kitty-core` → prints the full term list with
  definitions. So in that project the glossary is fetchable on demand but not surfaced in any action context I tried.
  [INFERENCE] The cause is consistent with F5: no action-reachable artifact has a `vocabulary` edge to the context.
  Not verified by tracing the graph.
- **[CONSUMER]** Core's separate legacy pipeline `src/glossary` (the "chokepoint") scans request text against seed files
  `.kittify/glossaries/<scope>.yaml` for scopes `spec_kitty_core` and `team_domain` by default
  (`chokepoint.py:32-34,140-157`). It does not read pack glossaries. Its legacy graph builder linked **every action to
  every glossary term** (`drg_builder.py:267-279`) and is marked demoted with no callers (`:296-298`).
- **[INFERENCE]** At the decided level there is no statement of how a glossary definition reaches an agent's prompt.
  The decided channels are: a listing by graph reachability that the seam is asked to drop; an unfiltered
  activation-wide dump aimed at gates and editors; and an advisory `applies_to` that filters nothing. The only
  implemented prompt-side delivery is core's names-plus-fetch-pointer, on the retiring shape.

### F7. What a participant sees when two packs define the same term differently

| Situation | Outcome | Tag |
|---|---|---|
| Same name, different context ids (any packs, any levels) | Both terms are in force and both are served. The term list is ordered by context id then term id; each entry carries `urn`, `contextId`, `packId`, `level`. Nothing ranks them and nothing warns | [DECISION] ADR-0049 d12; ADR-0076 d5; [CONTRACT] `VocabularyTermList.two-contexts.yaml` |
| Same context id, different levels | The higher level's copy replaces the lower whole. The loser's terms, including ones the winner omits, are not in force. Reported as `overridden` on effective reads; the ADR-0049 load warning is retired | [DECISION] ADR-0076 d1-d2 |
| Same context id, same level | Composition refused `pack_sibling_conflict` unless settled explicitly | [DECISION] ADR-0076 d1; ADR-0048 d9 (cited, not read) |
| Same avoided word under two terms | Two taboo entries; "leaves the gate to decide" | [DECISION] ADR-0076 d7; [CONTRACT] `TabooList.shared-word.yaml` |
| One context avoids a word that is another context's canonical term | Not addressed in anything I read. The taboo list is activation-wide with no context scoping, so the word would appear as taboo while also being a term in force | [INFERENCE] from ADR-0076 d7 plus ADR-0049 d14 |

- **[INFERENCE]** Contextual meaning is preserved in the data (URN, context id, pack, level) but not in selection. The
  model tells a reader *which* context each definition belongs to; it does not tell a reader *which context they are
  in*. That second half is exactly what `applies_to` would do if it were not advisory, and what the `vocabulary`
  edge would do if artifacts carried such edges.
- **[INFERENCE]** Provenance is preserved at pack granularity (`packId`, `level`, and the pack's own version/pin), and
  deliberately not at term granularity (ADR-0049 d5). Who defined a term, on what authority, from what source, and
  when, are not fields. The QA context works around this in prose: each definition begins "Per the ISTQB Glossary, …"
  (packs `packs/qa/glossaries/qa-glossary.glossary.yaml`).

### F8. Descriptive knowledge versus normative prescription

- **[INTENT]** The conceptual model has two families: "**Rules are followed**: directives, tactics, styleguides and
  similar. **Resources are used**: templates, assets, skills." Paradigms are "adopted"; procedures are "used inside a
  step" (charter `docs/context/conceptual-model.md:157-166`; `docs/glossary/charter/README.md:746-748`).
- **[INTENT]** The logical model places glossary contexts under the heading "Skills, glossary contexts, assets and
  templates … these are resources, used rather than followed" (charter `logical-model.md:697-700`).
- **[DECISION]** ADR-0049 d16 draws one explicit line: "A glossary `avoid` entry is not an anti-pattern … `avoid` is
  about words, an anti-pattern about practice."
- **[INFERENCE]** So the model distinguishes "followed" from "used", and glossary sits on the "used" side. It does not
  have a category for *descriptive domain knowledge* as such. A glossary context is the only descriptive kind, and it
  holds term definitions only: no facts, no domain rules-of-thumb, no entity relationships, no reference data, no
  explanation longer than a definition and examples. Organisational knowledge that is neither a term definition nor a
  prescription has no kind of its own in what I read. (Assets can carry arbitrary payloads; I did not investigate
  whether they are used that way.)
- **[INFERENCE]** The glossary is not purely descriptive either. `avoid` and `status: deprecated` are prescriptive
  about wording, and they are enforced by a consumer gate reading the taboo projection. The normative force lives in
  the consumer ("leaves the gate to decide"), not in the Charter model. Enforcement level for vocabulary is therefore
  outside the artifact, unlike directives, which carry their own enforcement vocabulary (not investigated here).

### F9. Two glossaries, by decision: the pack glossary and the repository's own docs glossary

- **[DECISION]** ADR-0029 (Accepted 2026-10-26): the charter repository owns "the charter glossary", authored in
  `site/.contextive/definitions.yaml`, generated into `docs/glossary/**` by doc-kitty. ADR-0049 d15 states this docs
  glossary "is not a pack glossary and is out of scope here".
- **[IMPL]** That file has three contexts: Charter (134 terms), Governance (28), Product lines (3); no term name is
  shared between contexts (probe in appendix). Term keys are `name`, `definition`, optional `aliases`, `meta.status`
  with values `canonical | proposed | deprecated` per the file header.
- **[INFERENCE]** The Charter product's own vocabulary is thus kept in a Contextive file with a status set
  (`canonical/proposed/deprecated`) different from the pack glossary's (`draft/active/deprecated`), and is not itself
  expressed as a glossary context in a pack. The service's Contextive projection goes pack → Contextive; the
  repository's own glossary goes Contextive → pages. The same organisation's vocabulary about Charter lives outside
  the mechanism Charter offers for vocabulary. Whether that is intended to converge is not stated in what I read.
- **[IMPL]** Overloaded words in that glossary are disambiguated in the term *name*, for example
  "Requirement (charter lever)", "Term (glossary)", "Supports — `supports` (CRG relation)". Core's `docs/context`
  does the same with a "Do NOT use when" row per sense (core `docs/context/orchestration.md:488,573,586,600`). Both
  are evidence that sense disambiguation is a real, recurring need that the term shape itself does not model.

## 3. Discrepancies

| # | Between | Discrepancy | References |
|---|---|---|---|
| D1 | Decision vs consumer | ADR-0018 asks core's seam to **drop** `vocabulary` entries from action-context delivery (DIV-106). Core's Python charter **delivers** activated, graph-reachable glossary packs into the action bundle (names + fetch pointer) | charter ADR-0018 `:166-167,465`; core `delivery_table.py:109-112` |
| D2 | Decision vs consumer | ADR-0049 d1/d11/d17 retire `glossary_pack`, the four scopes and core's glossary storage. Core at the pinned revision still has `ArtifactKind.GLOSSARY_PACK`, `GlossaryScope` with four members, seed files under `.kittify/glossaries/`, and the full `src/glossary` pipeline (6,383 lines). ADR-0049 d17 labels this "post-cutover core work", so this is a known pending state, not a contradiction | core `artifact_kinds.py:160`, `scope.py:21-36` |
| D3 | Pack sources vs consumer | Open-packs already ships the new shape (`glossaries/*.glossary.yaml`, `glossary_context:` URNs). Core's reader expects `*.glossary-pack.yaml` (`artifact_kinds.py:123`). I did not verify what core's pinned pack revision contains or how core reads the new shape | packs `packs/*/glossaries/`; core `artifact_kinds.py:123` |
| D4 | Intent vs pack content | The model supports vocabulary edges from any graph-authored kind and to individual terms. Shipped packs have one such edge, to a context, from one profile | packs `packs/writing/agent_profile.graph.yaml:64-67` |
| D5 | Intent vs intent | Logical-model relation table admits `enhances` for "every activatable X except mission_type and step_enhancement"; ADR-0076 treats a per-term merge as a possible future `enhances`-style rule and says terms "are not merged across copies" | charter `logical-model.md` relations table; ADR-0076 `:67,146-147` |
| D6 | Decision vs own repository | "The pack glossary is the only authored source of vocabulary" (ADR-0049 d15) while the charter repository's own glossary is authored as Contextive YAML outside any pack (ADR-0029), explicitly scoped out by d15 | charter ADR-0049 `:173-176`; ADR-0029 |
| D7 | Historical vs current | Legacy core modelled multiple senses per surface with per-sense provenance and confidence and an ambiguity conflict. The Charter model drops provenance and confidence and makes same-name-different-context a non-event | core `models.py:32-58`, `conflict.py:52-55`; ADR-0049 d5, d12 |
| D8 | Decision status | ADR-0050 d26 (mission types and steps link vocabulary through `term:` URNs) sits under "recommended defaults … pending ruling" in ADR-0050, while ADR-0049 d4 states the same as part of an Accepted decision. I did not check whether ADR-0053 ruled on d26 | charter `0050…md:363-368`; ADR-0049 `:127-129` |

## 4. Limitations and ambiguities

- No decided rule says how a participant (human or agent) determines which context governs a bare word at the point
  of work. `applies_to` exists for exactly this and is advisory by ruling.
- The taboo list is not context-scoped; behaviour when one context's avoided word is another context's term is not
  addressed.
- Term-level provenance, confidence and authority are deliberately absent. Source attribution is prose inside
  `definition`.
- No typed term-to-term relations and no outbound edges from terms; "specialises", "same as", "conflicts with" and
  cross-context equivalence cannot be stated.
- A context cannot be extended by another pack; it can only be replaced whole.
- Context ids are a flat namespace across the whole activation closure; the pack qualifier (`<pack>::term:…`) exists
  for references, not for identity under an activation.
- No shipped content exercises `applies_to`, `examples`, several contexts in one pack, or a `vocabulary` edge to a
  term, so there is no in-use evidence for those parts of the model.
- `mission_local` vocabulary (terms coined inside one Mission) is declared a runtime concern outside Charter
  (ADR-0049 d11); where it lives after core's pipeline retires is not stated in what I read.

## 5. Evidence relevant to Wayfinder design sessions

- **[INTENT]** wayfinder `docs/architecture/domain-language.md` (doc_status: draft) keeps a table "Words with more than
  one sense" (`:192-205`): `domain` has at least four senses, `context` five, plus `delegation` and `evidence`. It
  states "this page does not choose between senses" unless the Architect has ruled. Its glossary is "written as
  tables, so a term has no anchor of its own" (`:35-36`). This is the same need F7 and F9 describe, met by hand.
- **[INFERENCE]** The word "context" itself is overloaded across the ecosystem in a way that matters here: glossary
  context (bounded context of vocabulary), action context (what a step is given), activation context (charter
  glossary: "what the client is doing right now"), and Wayfinder's senses. A design discussion that says "context"
  without a qualifier will be ambiguous.
- **[DECISION]** Facts a 5.0 design can rely on as decided: bounded-context vocabulary; structural term address;
  same name in two contexts is legitimate; pack level is the only scope; vocabulary in force is a read of the
  activation; projections are generated, never hand-edited.
- **[INFERENCE]** Facts that are open: selection of vocabulary for a specific piece of work; the home of descriptive
  domain knowledge that is not a term; term-level provenance; relations between contexts.
- **[IMPL]** Historical lineage: quickstart had one flat `doctrine/GLOSSARY.md` with a per-term "Context:" line
  (`:22-30`), alongside an approach document `living-glossary-practice.md` that already speaks of ownership "per
  bounded context" (`:28,74`) and a `.contextive/` directory with `contexts/`. The bounded-context idea predates the
  Charter service; the flat single glossary was the practice.

## 6. Questions requiring Architect judgement

1. When an organisation has two contexts in force that both define "proof", what is supposed to tell a participant
   which one applies to the work in hand: the mission type, the step, the role or profile, the path, an explicit
   `vocabulary` edge, or the participant's own judgement?
2. Is `applies_to` intended to remain advisory, given that it is the only context-selection signal in the shape?
3. Is vocabulary meant to reach an agent's prompt at all, and if so through which read? ADR-0018 asks the seam to drop
   it; core currently delivers names with a fetch pointer; ADR-0076's reads name gates and editors as consumers.
4. Should the taboo list be context-scoped, so that a word banned in one domain is not flagged in another where it is
   the canonical term?
5. Is the loss of term-level provenance and confidence (ADR-0049 d5) acceptable for organisational knowledge whose
   authority differs term by term (a legal definition versus a team convention)?
6. Is a glossary context intended to be the home of descriptive domain knowledge in general, or only of term
   definitions? If the latter, is there meant to be a descriptive counterpart to the normative kinds?
7. Is the charter repository's own glossary (ADR-0029, Contextive-authored) meant to stay outside the pack glossary
   mechanism, or to become a glossary context?
8. Is whole-context override the intended long-term composition rule for a derived pack that wants to specialise a
   parent's vocabulary, or is a per-term rule expected?
9. Where does Mission-local vocabulary live once core's learning and clarification pipeline is retired?

## 7. Not verified / could not inspect

- The Charter service was not run. All service behaviour is read from Java source, contract examples and ADRs.
- `EndpointTable.java` and `GET /offering/kinds` were not read to settle which source kinds may carry a `vocabulary`
  edge and whether `enhances` is admitted between glossary contexts.
- ADR-0053, ADR-0074, ADR-0048, ADR-0040, ADR-0042, ADR-0043 and ADR-0064 were read only where grep surfaced a line;
  their full text was not read. ADR-0040/0042/0043 were not found to bear on vocabulary beyond the "sanitized shape"
  rule ADR-0049 cites.
- Whether name uniqueness (as opposed to id uniqueness) is enforced within one context: only id uniqueness was found
  (`packs/domain/GlossaryContext.java:74-75`). Alias collisions within or across contexts: no check found, not
  exhaustively searched.
- How core at the pinned revision reads the new `*.glossary.yaml` shape from its pinned pack revision (core's fetched
  pack tree is absent in the worktree).
- The `spec-kitty charter context` probe ran against `/home/user/spec-kitty` at f6b0050689, not the pinned core
  revision 5b8f2318c. The absence of glossary content in action context there was observed, and its cause inferred.
- spec-kitty-pack-composer: files mentioning glossaries were listed but not read; how the composer presents or edits
  glossary contexts is not covered.
- spec-kitty-events: not inspected for glossary event contracts (core `src/glossary/events.py`, `semantic_events.py`
  exist and were not read).
- Whether the docs-site link-checker or `check_docs.py terms` in the charter repo consumes the service's taboo
  projection or its own list (the definitions file header says aliases become `avoid` rules of `check_docs.py`).

### Appendix: reproducible probes

```bash
SRC=/tmp/claude-0/-home-user/8e7878bc-ed16-58f9-9a0e-caec07f98b23/scratchpad/rosetta/src

# Shipped contexts, field usage, and names defined in more than one context
cd $SRC/spec-kitty-open-packs/packs && python3 - <<'E'
import yaml,collections,glob
d=collections.defaultdict(list)
for f in glob.glob('*/glossaries/*.yaml'):
    y=yaml.safe_load(open(f)); T=y['terms']
    print(f,len(T),dict(collections.Counter(t['status'] for t in T)),'applies_to' in y,y.get('tags'),
          *(sum(k in t for t in T) for k in ('aliases','avoid','see_also','examples')))
    for t in T: d[t['name'].lower()].append(y['id'])
print({k:v for k,v in d.items() if len(v)>1})   # -> {'replay': ['spec-kitty-core','evd-glossary']}
E

# Every authored vocabulary edge in the pack sources (one hit)
grep -rn "relation: vocabulary" --include=*.yaml $SRC/spec-kitty-open-packs/packs

# No term/context reference field in the rule-kind schemas
cd $SRC/spec-kitty-charter && grep -n "term:\|glossary" \
  contracts/packs/schemas/{mission-type,directive,tactic,procedure,agent-profile,paradigm,styleguide,anti-pattern}.schema.json

# Vocabulary reads in the contract
grep -n "vocabulary/\|/artifacts/glossary" contracts/charter/openapi.yaml

# Charter repo's own docs glossary: contexts, sizes, shared names (none)
python3 -c "import yaml,collections;y=yaml.safe_load(open('site/.contextive/definitions.yaml'));d=collections.defaultdict(list);[d[t['name'].lower()].append(c['name']) for c in y['contexts'] for t in c['terms']];print([(c['name'],len(c['terms'])) for c in y['contexts']],{k:v for k,v in d.items() if len(v)>1})"

# Consumer: glossary in action context (live checkout, not the pinned revision)
cd /home/user/spec-kitty && spec-kitty charter context --action implement | grep -ci glossar      # 0
spec-kitty charter context --include glossary-pack:spec-kitty-core | head                          # full definitions
```
