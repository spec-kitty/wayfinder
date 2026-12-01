---
title: "R9: Future organisational intelligence boundary"
description: Historical research report on how the existing Charter ecosystem represents organisational structure, roles and authority, and where natural seams lie.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 10
  label: "R9 Organisational intelligence boundary"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** Report R9 of Operation Rosetta.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# R9: Future organisational intelligence boundary

Limited boundary reconnaissance. It records where organisational structure, authority and
accountability are represented today, and which of that Charter needs to resolve governance for a
piece of work. It designs nothing and proposes no change to Charter's responsibilities.

Repo keys: **C** = spec-kitty-charter@acb4b140b, **OP** = spec-kitty-open-packs@f608be11b,
**W** = wayfinder@0c1b32965, **K** = spec-kitty@5b8f2318c (core), **E** = spec-kitty-events@1774473df.

## 1. Scope and revisions inspected

Read in full or in the cited ranges:

- C `docs/context/conceptual-model.md` (all), `domain.md:27-166`, `system-context.md:20-87`,
  `audience/governance-lead.md`, `user-journeys/04`, `10`, `11`; `docs/glossary/governance/README.md`
  (headings and the entries cited); decision-status lines of ADR 0012, 0013, 0014, 0020, 0030-0034,
  0048, 0053, 0059, 0063, 0068, 0069, 0078, 0080; ADR-0031 amendments (`:30-75`);
  `contracts/charter/openapi.yaml:290-303`; `contracts/charter/schemas/Activation.yaml`,
  `ActivationConfig.yaml`, `PackLevel.yaml`, `ProfileSelection*.yaml`, `PackSourceRecord.yaml` (keys);
  `contracts/packs/schemas/{policy,charter,agent-profile,pack-descriptor}.schema.json` (keys and
  description).
- OP `packs/internal/{pack.yaml,README.md,presets/base.yaml}`, directory listing, one directive,
  internal glossary (grep); `packs/foundation/{pack.yaml,policy.yaml}`,
  `agent_profiles/human-in-charge.agent.yaml`, `routing_catalogs/default.routing-catalog.yaml:1-30`;
  `packs/architecture/agent_profiles/architect-alphonso.agent.yaml:1-45`.
- K `.kittify/charter/charter.md` (grep plus `:246-270`), `src/charter/activation/org_charter.py:108-201`,
  `src/specify_cli/status/actor.py:1-110`, `status/models.py:395-440`,
  `invocation/{org_profiles.py:1-60,router.py:1-50,record.py}` (field lists),
  `decisions/models.py`, `consolidation/approved_attestation.py:1-20`.
- E `decisionpoint.py:100-160` and field greps, `collaboration.py:75-87`, `diary.py:256-273`.
- W ADR-0001 (`:15-125`), `context/glossary.md:65-73`, `plans/strategic-design-conflicts.md:66-100`,
  `plans/design-sessions.md:120-135, 325-352`, `architecture/domain-decomposition.md:88-140`,
  `architecture/invariants.md:125-132`, `context/architect-response-2026-11-29-closeout.md:50-62`.

Not read: the Java service source (only file names and `x-source` pointers), ADR bodies other than
0031, the pack composer, the quickstart repository beyond one grep.

## 2. Findings

### F1. Charter has no entity for an organisation, a person or an actor. Authority is positional.

- **[CONTRACT]** The only credential in the Charter contract is a per-worktree bearer token that
  "proves the client to the service"; there is one token per worktree service
  (C `contracts/charter/openapi.yaml:291-303`). No operation carries a user, principal or actor.
- **[CONTRACT]** The stored activation document has five members: `schemaVersion`, `packs`,
  `selected`, `deactivated`, `languages` (C `contracts/charter/schemas/ActivationConfig.yaml:34-62`).
  It records what was chosen, never who chose it. Its revision is a content hash
  (C `Activation.yaml`, `revision`).
- **[CONTRACT]** A pack's provenance record is `kind, url, ref, path, commit`
  (C `contracts/charter/schemas/PackSourceRecord.yaml`): where the pack came from, not who
  registered it.
- **[CONTRACT]** "Organisation" appears only as a value of pack level: `built-in | org | project`
  (C `contracts/charter/schemas/PackLevel.yaml`). `pack.yaml` has no owner, maintainer or org-name
  key (C `contracts/packs/schemas/pack-descriptor.schema.json` properties: `schema_version, pack_id,
  pack_version, parent_pack, name, pack_level, depends_on, overrides, requires_core, pack_drg,
  mutability_policy, fallback_profile`).
- **[INTENT]** Hosted deployment adds "a standard login token"; the login flow and token format are
  open (C ADR-0034, Accepted with Clarification 2026-10-28, `:39`, `:54-69`). The conceptual model
  says "an admin proposes, and the project's update is the acknowledgement"
  (C `conceptual-model.md:381-382`). "Admin" is not defined in the glossary headings I listed.
- **[INFERENCE]** Every "who may" in the Charter model is answered by *position in the pack
  composition* (author of an artifact, a derived pack, the org level, the project), not by a named
  identity. Whoever can write the pack source or the project's `activation.yaml` holds the authority.
  Probe: `grep -rn -iE 'actor|principal|createdBy' contracts/charter/schemas` returns only
  `KindTaxonomy.yaml` (C).

Who may do what, as the conceptual model states it (all **[INTENT]**, C `conceptual-model.md`,
`doc_status: active`; decision records named where the page names them):

| Act | Who (as written) | Reference |
|---|---|---|
| Add, change, remove an artifact; suggest a selection | a derived pack | `:83-91` |
| Set integrity (open, extendable, locked) | the artifact's author; anyone further down may tighten only | `:141` |
| Require an artifact | an org, by a governing preset's must-have items | `:114-116`; ADR-0031 Accepted |
| Deactivate | one project, for itself; refused for a required artifact | `:117-118`, `:151-152`; ADR-0030 Accepted |
| Remove pack-wide | a derived pack; refused for locked | `:148-150` |
| Pin a role to a profile | a derived pack; a project cannot re-pin a role its org pinned | `:298-313`; ADR-0078 d3 |
| Acknowledge a pack upgrade | the project, by updating its active charter | `:366-375`; ADR-0033 Accepted |
| Change a project's charter from the hosted side | nobody; an admin may propose | `:381-382` |
| Police across repositories | out of scope for open-core (org CI); admin view is commercial | `:393-400` |

### F2. Two different authoring forms of the org "required floor" coexist: service vs core.

- **[DECISION]** Requirement is authored as a preset; a preset with at least one must-have item
  governs (C ADR-0031, Accepted, Amendment 2026-10-28). `org-charter.yaml` is retired in the service:
  a pack that ships it is refused by name (Amendment 2026-11-11, C `adr/0031…:60-73`;
  `domain.md:69`).
- **[IMPL] (Python charter)** Core still models `OrgCharterPolicy` with `org_name`,
  `interview_defaults`, eleven `required_<plural>` lists, `skill_namespace`, `governance_policies`
  (advisory only) and `extends` (K `src/charter/activation/org_charter.py:113-125, 136-201`).
  Deactivating an org-required id is refused (`RequiredArtifactDeactivationError`,
  K `src/charter/activation/activation_engine.py:183`).
- **[IMPL] (pack content)** The internal pack at the pinned open-packs revision already uses the new
  form: `presets/base.yaml` with `must_have: true` items (OP `packs/internal/presets/base.yaml`), and
  no `org-charter.yaml` exists anywhere under `packs/`
  (probe: `find packs -name org-charter.yaml` in OP returns nothing).
- **[INFERENCE]** `org_name`, `interview_defaults` and `governance_policies` are the only fields
  anywhere in the ecosystem that describe an organisation as such (a name, its default answers, its
  policies). They exist only in core's retired-in-service file. The service model carries no
  replacement for them, and I found no record saying where that information goes.

### F3. Roles, profiles, performers and humans: four concepts, one of them overloaded across repos.

Intended model (**[INTENT]**/**[DECISION]**, C `conceptual-model.md:223-323`; ADR-0032, 0069, 0078
all Accepted with amendments):

| Concept | Meaning | Note |
|---|---|---|
| Role | a kind of work a step asks for (planner, implementer, reviewer, operator); extensible by packs; removable and lockable like artifacts | `:246-249` |
| Profile | a named specialist with one primary role and optional alt-roles, a declared context, an ethos | `:253-261`; ADR-0069 |
| Performer | `agent` or `human`, declared on the profile; absent reads as agent | glossary governance `:162`; ADR-0078 d4 |
| Operator (role) | "the role a human fills, the Human in Charge"; only a human-performed profile may take it; never served by the fallback | `:315-323`; glossary `:146` |
| Step to profile link | steps name roles, never profiles; roles are the only link | `:234-236`; ADR-0032 |
| Specialization | `specializes_from` edge between two `agent_profile` nodes, never a field | C `domain.md:87` |
| Selection order | pin and performer filter, role fit, longest lineage, `routing-priority`, tie returned to client, declared fallback, else refusal | `:263-294`; glossary `:198` |
| Role pin | pack-root `policy.yaml` `role_pins`; tighten-only; conflict across packs | **[CONTRACT]** C `contracts/packs/schemas/policy.schema.json:17, 95` |

- **[IMPL] (pack content)** `human-in-charge` is a shipped profile: `role: operator`,
  `performer: human`, description "The Human in Charge remains accountable for the deliverable",
  `canonical-verbs: approve, decide, execute` (OP `packs/foundation/agent_profiles/human-in-charge.agent.yaml`).
  This is the one place a pack artifact states accountability. It is prose on a profile.
- **[IMPL] (pack content)** `foundation` declares `fallback_profile: generic-agent` and locks it in
  `policy.yaml` (OP `packs/foundation/pack.yaml`, `policy.yaml`).
- **[IMPL] (pack content)** Profiles carry a `collaboration` block: `handoff-to`, `handoff-from`,
  `works-with` naming roles, plus `output-artifacts` and `canonical-verbs`
  (OP `packs/architecture/agent_profiles/architect-alphonso.agent.yaml:21-45`). That is a small
  team-topology description inside each profile.
- **[CONTRACT]/[IMPL]** `delegates_to` has two lives. As a graph relation it is retired in the
  service (C `domain.md:86`, citing ADR-0077). As a field it is live on mission substeps
  (OP `packs/foundation/missions/software-dev/software-dev.mission-type.yaml:60` and 25 more;
  contract schema `MissionSubstepDelegation.yaml` exists). The core glossary shipped in the pack still
  defines the relation as "a runtime handoff, one agent profile handing work to another … No shipped
  artifact emits it" (OP `packs/foundation/glossaries/spec-kitty-core.glossary.yaml:908`).
- **[CONSUMER]** "Role" on a core status event is a different, closed vocabulary:
  `implementer | reviewer | system`, "set by the action, never by the profile"
  (K `src/specify_cli/status/actor.py:53-66`). Charter's role is open and pack-defined. Same word,
  two models, in two repositories.
- **[INTENT] (research appendix, not re-verified by me in code)** Core's profile selection is a
  weighted score in which role is a 10% signal, lineage is not ranked and ties yield one winner; it
  "diverges from the model's selection order on most points" (C `conceptual-model.md:441-443`).
  **[CONSUMER]** Core's dispatch router describes itself as a deterministic mapping "over canonical
  role verbs and profile domain keywords" (K `src/specify_cli/invocation/router.py:1-6`).

### F4. Accountability and decision records live in Core and Events, not in Charter.

| Concept | Lives in | What it records | Reference | Tag |
|---|---|---|---|---|
| Status-event actor | Core writes; Events decodes | `{tool, role, profile, model}` (+ optional `profile_source`); `profile` comes from the dispatch binding | K `status/actor.py:9-21`; E `diary.py:265-273` | CONSUMER |
| Review independence | Core | two identities `tool:model:profile` are independent only when tools differ or a segment recorded on both sides differs; role is never compared | K `status/models.py:411-427` | CONSUMER |
| Operator attestations | Core (status event log) | a forced self-transition with `reason_source = "operator"` and `policy_metadata["attestation"]` | K `consolidation/approved_attestation.py:11-18` | CONSUMER |
| Decision Moment ledger | Core | question, options, `final_answer`, `rationale`, `opened_by`, `resolved_by`, mission id | K `decisions/models.py:114-136` | CONSUMER |
| Decision point events | Events contract | `actor_type: human|llm|service`, `authority_role: mission_owner|advisory|informed`, `mission_owner_authority_flag/_path`; resolved and overridden states "require human mission-owner authority" | E `decisionpoint.py:104-107, 146-152, 238-241` | CONTRACT |
| Participant identity | Events contract | "SaaS-minted, mission-scoped" id, `human | llm_context` | E `collaboration.py:75-87` | CONTRACT |
| Op (profile invocation) record | Core; Events has `profile_invocation.py` | `profile_id`, `action`, `actor`, `governance_context_hash`, outcome, `evidence_ref` | K `invocation/record.py:45-81` | CONSUMER |
| Activation document | Charter service; core activation ledger file | selections and exclusions; no actor, no time | C `ActivationConfig.yaml` | CONTRACT |
| Pack source record | Charter service | `kind, url, ref, path, commit` | C `PackSourceRecord.yaml` | CONTRACT |
| Mission decision ids in ADRs | Charter repo prose | operator rulings cited as `DM-…` ids under `kitty-specs/*/decisions/` | C `adr/0031…:45-51` | IMPL |
| Architect approval act | Wayfinder | ADR `Status: Accepted` naming the Architect, or frontmatter `verified.by: human:<login>`; role holder from CODEOWNERS | W `adr/0001…:84-116` | DECISION (W ADR-0001, Accepted 2026-11-29) |

- **[DECISION]/[INTENT]** The Charter service "appends none" to the event ledger; if a governance
  change such as an activation ever needs an event, it "is defined in spec-kitty-events and emitted by
  the core's one canonical event writer, not by the charter service" (C `system-context.md:56, 71-74`).
- **[INFERENCE]** The records that say *who decided, who approved, who is independent of whom* are
  already outside Charter. The link from those records back to Charter is by id only: a `profile` id
  in the actor, a `profile_id` and `governance_context_hash` in the Op record.
- **[UNCERTAIN]** Whether core sets `authority_role` on decision events, and to what. Core's
  `decisions/emit.py:67` fixes `actor_type` to `"human"` by default; a grep for `authority_role` in
  `src/specify_cli/decisions/` returned nothing. Not traced further.

### F5. Organisational knowledge is embedded in Charter artefacts as ordinary rule content.

- **[IMPL] (pack content)** The internal pack is, by its own description, "the doctrine that governs
  contributors, maintainers, and the core team" (OP `packs/internal/README.md:1-8`). Its contents are
  how one team works: who lands PRs and that "the maintainer never merges"
  (`glossaries/spk-internal-glossary.glossary.yaml:25`), "the operator-only act of publishing"
  (`:233`), tracker triage and label conventions, cloud-session dispatch, executive debriefs,
  postmortems (19 procedures, 6 directives, 57 anti-patterns such as
  `agent-merges-the-mainline`, `deciding-silently`, `setting-priority-p0-silently`,
  `landing-a-draft-pr-without-asking`). Its governing preset makes much of this a required floor
  (OP `packs/internal/presets/base.yaml`).
- **[IMPL] (core project charter)** Core's own charter document states its authority structure in
  prose: "the operator (human-in-command)", "The operator merges. Implementers never merge", and an
  agent "must assign that ticket to the Human-in-Charge (HiC)"
  (K `.kittify/charter/charter.md:250, 266, 678`). It also cites "operator ruling" and "operator and
  CEO ruling" as the source of amendments (`:7-18`).
- **[IMPL] (pack content)** Glossaries carry team vocabulary and product-line knowledge (Team Kitty,
  hosted relay, the "tool vs agent" naming rule agreed 2026-02-15;
  OP `spk-internal-glossary.glossary.yaml:351-353, 501, 507`). C also owns a `product-lines` glossary
  (C `docs/glossary/product-lines/`).
- **[IMPL] (pack content)** The routing catalog holds model-to-task fit scores, "editorial judgment,
  not benchmarked", with quality and cost sensitivities per task type
  (OP `packs/foundation/routing_catalogs/default.routing-catalog.yaml:1-30`); the contract serves it
  with policy, weights, cost and tier-constraint schemas (C `contracts/charter/schemas/RoutingCatalog*.yaml`;
  ADR-0080 Accepted). That is a spending and capability policy expressed as a Charter kind.
- **[INTENT]** The project creed is "the project's own voice": prose plus value weights, registered
  with the active charter (C `conceptual-model.md:347-349`; ADR-0014 Accepted, superseded in part).
  The core interview collects answers such as `review_policy` and `risk_boundaries`
  (K `src/charter/activation/interview.py:210, 214`).
- **[INFERENCE]** Charter makes no distinction between a rule about the work ("write the test
  first") and a rule about the organisation ("only the operator publishes"). Both are directives,
  procedures or anti-patterns of the same kinds, selected by the same levers. The only structural
  marker of "this is about our organisation" is the pack it ships in and that pack's level.

### F6. Wayfinder names the distinctions but has not placed them.

- **[DECISION]** Architectural authority belongs to a role (Architect), held by a human, shown by
  CODEOWNERS, conferred by one recorded act, attributed with an actor id `human:<github-login>`
  (W ADR-0001 §1-§3, Accepted). Delegating or handing over approval is open (D-12, `:104-106`).
- **[INTENT] (draft)** "Human in Charge": "humans hold authority over objectives, governance,
  delegation and architectural decisions. Authority, not a mandatory approval step"
  (W `context/glossary.md:66`, `doc_status: draft`); INV-12 is "upheld by: Charter, Mission Engine"
  (W `architecture/invariants.md:125-131`, draft).
- **[INTENT] (draft)** Candidate subdomains separate Governance ("Authority, policy, guard,
  delegation") from Collaborative execution ("Participant, assignment, execution request, outcome");
  "Governance and work definition are distinct concerns but may legitimately share a coherent model
  in Charter" (W `architecture/domain-decomposition.md:128-139`, draft).
- **[INTENT]** The Architect asks discussion to distinguish semantic ownership, decision authority,
  information stewardship and physical persistence, as "candidate conceptual distinctions, not newly
  ratified architectural invariants" (W `context/architect-response-2026-11-29-closeout.md:59-61`).
  C-08 is open: "whether 'Authority' is human authority, governance authority or both"
  (W `plans/strategic-design-conflicts.md:78-82`); session question 5.5 lists four senses of
  "authority" (W `plans/design-sessions.md:344-349`).
- **[INFERENCE]** Applying the four distinctions to today's evidence (not a proposal, a reading):
  for "who is accountable for a work package", *semantic ownership* is unstated; *decision authority*
  is the human at the CLI (operator) and, for architecture, the Architect; *information stewardship*
  is split between a pack artifact (the `human-in-charge` profile, pins) and core's status events;
  *physical persistence* is pack files, `activation.yaml` and `status.events.jsonl`.

### F7. What Charter needs versus what it happens to contain

Charter's job, as its own documents state it: "it resolves the packs a project draws from into the
guidance for one action" (C `audience/governance-lead.md`), i.e. resolve the active charter against
an activation context and return what applies to a step (C `conceptual-model.md:360-364`).
The whole table is **[INFERENCE]**; each row cites the evidence it rests on.

| Genuinely needed to resolve applicable governance | Currently contained, not needed for that resolution |
|---|---|
| The project's active charter: packs by id and version, selected, deactivated, languages (`ActivationConfig`). Resolution answers from it. | Who made each selection or exclusion, and when. Charter does not hold it today and resolution does not read it; if it were wanted it would be an accountability fact, not a resolution input. |
| Pack composition and level order (`pack_level`, `parent_pack`, `depends_on`). Needed for layer merge, tighten-only integrity, and which packs may build on which (glossary governance `:156`). | That a level is called "org", and any description of the organisation behind it (`org_name`, `interview_defaults`, `governance_policies` in core's `org-charter.yaml`). Resolution needs an ordering, not an organisation. |
| The required set (governing preset must-have items) and integrity levels (`policy.yaml`). Needed to refuse a deactivation or alteration. | The reason the organisation requires it and who in the organisation decided so. Not recorded anywhere in Charter. |
| Role tokens; each profile's primary role, alt-roles, performer, declared context, `specializes_from` lineage, `routing-priority`; role pins; the declared fallback. All are inputs to the selection order (glossary `:198`). | A profile's `collaboration` block (`handoff-to`, `handoff-from`, `works-with`), `max-concurrent-tasks`, `avatar-image`, and accountability prose such as "remains accountable for the deliverable". None is a selection input in the documented order. They describe how a team is arranged and who answers for what. |
| That a profile is human-performed. Needed so a step asking for the operator is served by a human-performed profile or nothing. | Which human. Charter never knows; the client "asks the Human in Charge" (C journey 11, step 7). |
| The relationship graph (requires, suggests, supports, tension, scope edges from a mission type and from `action:` nodes). | Nothing organisational; listed for completeness. |
| The activation context: mission type, step, language or framework. | Mission identity, work-package identity and the actor doing the work. These stay in core (status events, Op records). |
| Rule and resource content that applies to the step, whatever it is about. Charter must deliver it. | The *classification* of that content as organisational knowledge: maintainer workflow, who may merge or publish, tracker and reporting practice (internal pack), and the authority prose of core's `charter.md`. Charter carries it because it is authored as directives, procedures and anti-patterns; it resolves it like any other rule and does not interpret it. |
| Glossary contexts and terms in force for the step. | The fact that some terms encode team agreements and product-line structure (Team Kitty, Brain Kitty, the 2026-02-15 naming rule). |
| Borderline: the routing catalog and model recommendation. The contract serves a recommendation under an activation (ADR-0080), so the service needs the catalog to answer. | Borderline: the catalog's content is cost and capability policy of whoever authored it. Whether a model recommendation is "governance for a piece of work" is a judgement call. |
| Borderline: the project creed and value weights. The model says they tell agents the intent and feed heuristics (`conceptual-model.md:347-353`). | Borderline: the creed is also the project's statement of identity and priorities. The numeric layer is gated by an experiment (`:336-337`). |

### F8. Dependencies that would complicate a later separation

1. **[IMPL]/[DECISION]** Activation semantics depend on the org level. Core's effective set is the
   allow state minus exclusions, where a deny "never removes an org-required id"
   (K `CLAUDE.md`, Activation Ledger section; `activation_engine.py:183`). In the service the required
   set is derived from governing presets in the closure (C ADR-0031). The "floor" is defined by where
   a pack sits, so the meaning of "org" cannot be removed from activation without replacing that
   ordering concept.
2. **[DECISION]** Profile selection depends on org structure through role pins: "a project cannot
   re-pin a role its org pinned", and an org may refine a pinned reviewer "for different parts of its
   structure" (C `conceptual-model.md:298-313`). Org structure is expressed as a specialization
   lineage of profiles.
3. **[INTENT]** Human authority is expressed as a role and a profile inside packs (operator,
   performer `human`). INV-12 names Charter as one of two upholders (W, draft). The accountable
   human's identity is not in Charter.
4. **[CONSUMER]** Actor identity lives in core status events as `tool:model:profile`. The `profile`
   segment is a Charter profile id. Review independence is computed on it
   (K `status/models.py:411`). A human reviewer has no distinct identity in that triple beyond
   whatever `tool` string is recorded; I did not verify what a human-performed review records.
5. **[CONSUMER]** Core resolves "charter-activated ∩ org-provenance" profiles for dispatch
   (K `src/specify_cli/invocation/org_profiles.py:1-22`). Provenance by layer ("org") is read from the
   profile repository, so core behaviour already branches on which level a profile came from.
6. **[CONTRACT]** The Events contract already has an authority vocabulary (`mission_owner`,
   `advisory`, `informed`; `human | llm | service`) that shares no terms with Charter's
   (`operator`, `performer: human | agent`). Two authority vocabularies exist with no mapping I could
   find.
7. **[IMPL]** Organisational rules are stored as the same artifact kinds as work rules (F5). Nothing
   in a directive or procedure marks it as organisational, so separating them later would need a
   classification that does not exist today.
8. **[DECISION]** The open-core boundary places cross-project views, tenants and org reporting in
   the commercial line (C ADR-0034; `conceptual-model.md:393-400`). Anything that aggregates across
   projects is already ruled outside the open-core service.

## 3. Discrepancies

| # | What | Between | Evidence |
|---|---|---|---|
| D1 | `org-charter.yaml` retired and refused by the service; still the live model in core | service decision vs consumer implementation | C ADR-0031 Amendment 2026-11-11; K `org_charter.py:136-201` |
| D2 | Core's `CLAUDE.md` says the internal pack carries `org-charter.yaml`; the internal pack at the pinned open-packs revision has none and uses `presets/base.yaml` | consumer documentation vs pack content | K `CLAUDE.md` (Pack Tiers section); OP `packs/internal/` listing. Core's own pinned ref for the internal pack was not checked. |
| D3 | "Role": open, pack-extensible in Charter; closed `implementer/reviewer/system` on core status events | intended semantics vs consumer implementation (homonym) | C `conceptual-model.md:246-247`; K `status/actor.py:53-66` |
| D4 | `delegates_to`: retired as a relation, live as a substep field, and still defined as a profile-to-profile handoff relation in the shipped core glossary | service decision vs pack content vs historical glossary | C `domain.md:86`; OP software-dev mission type `:60`; OP core glossary `:908` |
| D5 | Selection order: ruled order in Charter; weighted score in core | intended semantics vs consumer implementation | C `conceptual-model.md:441-443` (Charter's own research note, 2026-10-26; not re-verified) |
| D6 | "Governance Resolution" in the core glossary is the existence and compatibility check; "resolution" in the service is computing an answer from the active graph | historical glossary vs service terminology | C `domain.md:136` |
| D7 | Authority vocabulary: Events `mission_owner/advisory/informed`; Charter `operator` and `performer`; Wayfinder `Architect` and Human in Charge | published contract vs intended semantics vs Wayfinder decision | E `decisionpoint.py:104-107`; C glossary `:146, :162`; W ADR-0001 |
| D8 | Journey 04 and 11 mark several operations "envisioned" or "missing"; the contract at this revision has `role_pins` in the policy schema and `ProfileSelectionRead` | design-doc status tables vs published contract (the journeys may be stale) | C journeys 04, 11; C `policy.schema.json:95`; `ProfileSelectionRead.yaml` |

## 4. Limitations and ambiguities

- **[UNCERTAIN]** "Operator" is used for at least three things: the Charter role a human fills; the
  person at the CLI whose rulings are cited in ADRs ("operator ruling"); and, in core's charter, the
  "human-in-command" who merges. The documents do not say these are one concept.
- **[UNCERTAIN]** "Admin" (hosted side, proposes changes) has no definition I found.
- **[UNCERTAIN]** Whether the commercial line (Brain Kitty) is where organisational structure is
  expected to live. The conceptual model places "org reporting" and the cross-project admin view
  there and says nothing more.
- The right-hand column of F7 depends on reading "resolve applicable governance" narrowly. If
  resolution is taken to include "tell the client a human must act", then performer is needed; if it
  includes "tell the client which model to use", the routing catalog is needed. I marked both.
- Wayfinder pages other than ADR-0001 are `doc_status: draft`; their content is intent under
  discussion, not approved architecture.

## 5. Evidence relevant to Wayfinder design sessions

- C-08 and session 5.5 (is "authority" one concept or several): the evidence shows at least five
  carriers today: pack position (level, derivation), integrity and requirement levers, role pins,
  the operator role with a human performer, and the Events decision-point authority role. They are
  not connected to each other by any record I found (F1, F3, F4, D7).
- Candidate subdomains Governance vs Collaborative execution: participant and assignment facts
  (actor, profile binding, independence, attestations) are in Core and Events; authority, policy and
  guard facts are in Charter; delegation is in both (`delegates_to` on substeps in packs, dispatch
  and Op records in core) (F3, F4).
- The four candidate distinctions: the `human-in-charge` profile and core's status actor are a
  worked example where stewardship and persistence are split across two repositories for one
  question ("who answers for this work package") (F6).
- INV-12 names Charter as an upholder. What Charter holds toward that is the operator role, the
  performer flag, role pins and the refusal to serve the fallback for the operator role. It holds no
  human identity (F1, F3).
- Organisational rules and work rules are the same kinds in the same graph (F5, F8.7).

## 6. Questions requiring Architect judgement

1. Is "organisation" in Charter only an ordering of packs (a level), or is it meant to denote an
   accountable party? Today's contract supports only the first reading.
2. Are the Charter role "operator", the CLI "operator" cited in rulings, and Wayfinder's "Human in
   Charge" one concept or three?
3. Is a profile's `collaboration` block (handoffs, works-with) part of governance resolution, or is
   it a description of team arrangement that profiles happen to carry?
4. Is `org_name` / `interview_defaults` / `governance_policies` information intentionally dropped
   with the retirement of `org-charter.yaml`, or is it unhoused?
5. Should rules about how an organisation works (who merges, who publishes, triage practice) be
   distinguishable from rules about the work itself, or is "it is all just rules in a pack" the
   intended model?
6. Do the Events authority vocabulary (`mission_owner`, `advisory`, `informed`) and Charter's
   (`operator`, `performer`) describe the same thing?
7. Is the routing catalog (cost and capability policy) governance for a piece of work, or
   organisational policy that Charter serves for convenience?
8. Which of the four candidate distinctions does "the artifact's author sets integrity" express:
   semantic ownership or decision authority?

## 7. Not verified / could not inspect

- Java service source: not read. Service behaviour is stated only from contracts, ADRs and
  `x-source` pointers (for example `ProfileSelection.java`, `OrgCharterRetirementTest.java` exist by
  name).
- ADR bodies of 0014, 0020, 0030, 0032-0034, 0048, 0053, 0059, 0068, 0069, 0077, 0078, 0080: only
  status lines and what other pages quote. ADR-0077's retirement of `delegates_to` is taken from
  `domain.md:86`.
- Core's weighted profile selection (D5): taken from Charter's research appendix, not re-read in
  core code.
- What a human-performed review records as the status actor; how core sets `authority_role` on
  decision events.
- Core's pinned open-packs ref for the internal pack (D2).
- The pack composer and the quickstart repository (one grep only; "Human in Charge" appears in
  quickstart dashboard specifications, not followed up).
- No command was run against a live service or the `spec-kitty` CLI; all probes are file reads and
  greps.
