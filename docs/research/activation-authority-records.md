---
title: The activation authority records
description: Passages of the accepted Charter and Core records on authority over the Active Charter, set out by aspect, without a reconciliation.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, activation, authority, historical-evidence]
related:
  - research
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - plans/charter-integration-dependencies
  - ref: context/architect-direction-2026-12-01-coherence
    note: Section 1, "Activation authority", asks for this.
---

# The activation authority records

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a reconciliation.**
> The Architect asked
> ([direction](../context/architect-direction-2026-12-01-coherence.md),
> section 1, "Activation authority") that the records on activation authority
> be examined by aspect: "Present the relevant passages and their consequences
> before proposing reconciliation or supersession." This page presents them.
> It proposes no reconciliation and prefers no reading. It was prepared from
> the records only, on 2026-12-01, against Charter at `acb4b140b` and Core
> main at `538f41cfc`; nothing was run. One researcher prepared it and it
> has not been independently verified. "Draft" above means unapproved.

> [!NOTE]
> **Note added 2026-12-01.** On 2026-12-01 the Architect gave direction on
> this question: "In a multi-user environment, the service wins by default.
> Though, in general: the service is autorative, the local copy serves to
> identify discrepancies, or recover from failed persistance/changes. The
> operator decides what happens."
> ([interview](../context/architect-interview-2026-12-01.md), answer 4). The
> analysis below is kept as written. It does not change the component
> records.

## In brief

- **About today, every record agrees.** Until activation is routed to the
  Charter service, Core's own files are the authority.
- **About the state after routing, the records contradict in words on which
  copy is the authoritative record.** Core's record calls the
  service authoritative and its own file "the mapped local copy". Charter's
  later record calls the local file "the source of truth" and the service's a
  "written-through copy". Both agree that two copies exist and that answers
  are served from the service's copy. What they are opposed on, as far as the
  records state, is which copy prevails when they differ; scope and object are
  not stated (section 5).
- **On deployment topology the records contradict, and one of them says so.**
  Core's record says the service is local-only; Charter's allows a hosted
  option and notes that Core's record disagrees until Core amends it.
- **On who may select or change governance, on persistence, and on
  consumption of guidance, no contradiction was found.**
- **A summary omits the time clause.** Core's contributor guide gives the
  post-routing sentence without its "until then" clause. Earlier research
  (Operation Rosetta, R4) took its account from that summary.

## What the records say

Scope. This is a reading of decision records only. Nobody ran the Charter service or Core for it. Sources: Charter repository at `acb4b140b`; Core at `538f41cfcf` (current main of the pinned checkout). "Charter" below means the `spec-kitty-charter` repository. "Core" means `spec-kitty`. No reconciliation, supersession or preferred reading is proposed here.

Two terms that are easy to confuse:

- **Core's activation ledger**: the file `.kittify/charter/activation.yaml` in a project (Core ADR 2026-10-19-1).
- **The service's activation document**: an `ActivationConfig` stored by the Charter service under an opaque `activationId` (Charter ADR-0020 D2, ADR-0038).

Core's own record says these do not hold the same content: "`activation.yaml` does not hold the charter contract's full `ActivationConfig`. Packs, languages and context activations stay in their current homes" (Core 2026-10-19-1, Amendment 2026-10-20, `contract_document_scope`).

## 1. The passages

Ordered by decision date. Status is each record's own status line as read.

| # | Date | Repo, record, part | Status of the record | Passage |
|---|---|---|---|---|
| P1 | 2026-10-03 (accepted 2026-10-19) | Core 2026-10-03-1, body, *Service boundary* | Accepted, with Amendment 2026-10-19 | "The service is local-only. It is scoped per worktree because each worktree can carry different charter and pack inputs" |
| P2 | 2026-10-16 | Core 2026-10-16-1, D-2 | Accepted; amended 2026-10-20 | "Activation **stays in core as-is for GA**." |
| P3 | 2026-10-19 | Charter ADR-0010, d2 | Accepted 2026-10-27 (provisional since 2026-10-19); d2 clause superseded by ADR-0020 per ADR-0020's own header | "the reads that `charter.activation` makes of offering data. Activation's own state logic stays in core." |
| P4 | 2026-10-19 | Charter ADR-0011, d1 and d2 | Accepted 2026-10-27; superseded in part by ADR-0034, 0038, 0041; amended by ADR-0018 | "There is no Python fallback and no cached last-good answer." and "one worktree, loopback, a token readable only by the user, read operations only" |
| P5 | 2026-10-19 | Charter ADR-0013, d1 | Accepted 2026-10-27; superseded in part by ADR-0033 | "**One activation ledger is the single authority.** A new activation ledger file in the project's charter directory holds both the allow state and the deny state." |
| P6 | 2026-10-19 | Charter ADR-0013, Status | same | "Activation state belongs to core" |
| P7 | 2026-10-19 | Core 2026-10-19-1, Decision 1 | Accepted; amended 2026-10-20, 10-25, 10-31, 11-01 | "`.kittify/charter/activation.yaml` (git-tracked) is the single authority for activation." |
| P8 | 2026-10-19 | Core 2026-10-19-1, Decision 2 | same | "The effective set is computed once, in `charter.activation`." |
| P9 | 2026-10-19 | Core 2026-10-03-1, Amendment 2026-10-19 | Accepted | "The cutover covers every offering read, including the reads `charter.activation` makes of offering data; activation's own state logic stays in core." |
| P10 | 2026-10-19 | Core 2026-10-03-1, Amendment 2026-10-19 | Accepted | "The CLI starts one charter service per worktree on first use, on loopback with a per-worktree token [...] it is limited to read operations and has no browser-facing surface." |
| P11 | 2026-10-19 | Core 2026-10-03-1, second Amendment 2026-10-19 | Accepted | "Activation state is read from and written to `.kittify/charter/activation.yaml` through the seam `charter.activation.activation_ledger`" |
| P12 | 2026-10-20 (operator ruling quoted in ADR-0020 Context) | Charter ADR-0020, Context | Accepted 2026-10-27 (proposed 2026-10-20); superseded in part by ADR-0033 | "We will never read a project's config directly. This service is intended to be stand-alone, and hosted-first. Any activation of charter elements must therefore happen against an identifier, and stored on the service's repository." and "Core owns the interview, and the config is written there." |
| P13 | 2026-10-20 | Charter ADR-0020, D2 | same | "The service stores activation documents in its own repository [...] It never reads a project's files." and "The charter service is agnostic of projects" |
| P14 | 2026-10-20 | Charter ADR-0020, D5 | same; D5 carries the note "*Superseded in part by ADR-0033*" | "Once an activation operation is routed to the service (ADR-0021 D5, after 1.0.0), the service's document is the one in force. Core's files then hold what its seam last mapped from a fetched document. When they differ, the service wins and core fetches again [...] Until then, core's files are the authority, behind the in-process backend." |
| P15 | 2026-10-20 | Charter ADR-0020, header | same | "ADR-0013 decisions 1, 6 and 7: the ledger is not a file in the project, core does not own it" and "ADR-0010 decision 2: 'activation's own state logic stays in core'. The state moves to the service (D5)." |
| P16 | 2026-10-20 | Charter ADR-0020, *Requests to core* | same | "Amend core ADR `4.x/2026-10-16-1`. Activation state moves to the service for the cutover. Accepted in core's response of 2026-10-20: the service is authoritative after the 1.0.0 cutover" |
| P17 | 2026-10-20 | Core 2026-10-16-1, Amendment 2026-10-20 (R2) | Accepted | "After the charter contract's 1.0.0 remote cutover, the charter service is authoritative for activation, and core's activation ledger (`.kittify/charter/activation.yaml`) is the mapped local copy. Until then the activation ledger stays core's authority, and an anti-corruption layer maps its content onto the contract" |
| P18 | 2026-10-20 | Core 2026-10-19-1, Amendment 2026-10-20, R2 | Accepted | "after the 1.0.0 remote cutover the charter service is authoritative and core's file is the mapped local copy." |
| P19 | 2026-10-20 | Core 2026-10-19-1, Amendment 2026-10-20 | Accepted | "Core keeps its semantics [...] The difference from the charter service (required and locked are always active on read) is logged as a divergence and settled before the remote cutover." |
| P20 | 2026-10-26 | Charter ADR-0033, Context | Accepted 2026-10-26; d6 superseded in part by ADR-0048; d5 amended by ADR-0053 | "The concept session reversed both points. The active charter is the project's plate: what it chose. The project owns it, and a hosted service must never change it on its own." |
| P21 | 2026-10-26 | Charter ADR-0033, d1 | same | "**The local `activation.yaml` is the source of truth.** It acts as a write-through cache: a change to it results in a call to the service. The service-side copy is what the activation and resolution answers come from." |
| P22 | 2026-10-26 | Charter ADR-0033, d2 and d3 | same | "On a cold start the local file is checked against the service's copy, or used to register it." and "When the two disagree on a cold start, the CLI shows the difference and warns before it re-registers the local file. The hosted side never changes a project's charter on its own: an admin proposes, and the project's update is the acknowledgement." |
| P23 | 2026-10-26 | Charter ADR-0033, d4, d7, d9 | same | "There is no separate per-Mission charter." and "An upgrade never writes a project's active charter." and "The register and resolution operations, and where the notice appears in an answer, are left to later records." |
| P24 | 2026-10-26 | Charter ADR-0033, supersession list | same | Supersedes in part "ADR-0013 decision 1: the 'one activation ledger is the single authority' wording" and "ADR-0020 decision 5 ('the service wins' on a divergence)." |
| P25 | 2026-10-26 | Charter ADR-0034, d1 and d4 | Accepted, with Clarification 2026-10-28 | "**Local**: the CLI spawns a local service and connects to it. It keeps working offline. **Hosted**: the CLI is configured with a remote endpoint [...] When the host is unreachable, it fails closed" and "Core ADR `4.x/2026-10-03-1` should be amended [...] Core makes this change in its own repository; this record does not." |
| P26 | 2026-10-27 | Charter ADR-0038, d2 and Amendment 2026-11-06 | Accepted; superseded in part by ADR-0041 | "`activations/<id>/` the activation documents, keyed by their opaque activationId" and later "`activations/` is no longer reserved: the activation API is served" |
| P27 | 2026-10-28 | Charter ADR-0041, Out of scope | Accepted 2026-10-29 | "Because one instance may serve many projects, state the service holds (the activation copy, the ETags) will need to be keyed per project" |
| P28 | 2026-11-03 | Charter ADR-0055, D1 | Accepted | "The charter service answers the cutover reads and writes from its own Java domain: the layer merge; activation and cascade; [...] the effective reads; the activation register." then "Only then does core change its integration" |
| P29 | 2026-11-26 (page date) | Charter `docs/architecture/offering-and-activation.md`, *Who holds what* | `doc_status: draft`; not an ADR | The activation document is held by "Core's files until activation routes to the service, then the service". Same row: "The local file is the source of truth and is written through to the service; on a cold-start divergence local wins, visibly" |

Which decisions are in force, by the records' own status notes:

- **Charter.** ADR-0033 is Accepted and is the latest Charter record on this point. ADR-0013 d1 and ADR-0020 D5 are superseded in part by it, in the words of P24. The rest of ADR-0020 (D2 the stored document, D6 the two build modes, D12 hosted-first) is not marked superseded. ADR-0011 d1 (fail closed) stands; its loopback-only rule is superseded in part by ADR-0034.
- **Core.** All three Core records are Accepted. None was amended after 2026-10-26 on this point. No file under Core's `docs/adr/` or Core's `CLAUDE.md` mentions Charter ADR-0033 or ADR-0034. Core's 2026-10-03-1 carries no amendment for the hosted option that ADR-0034 d4 says "core owes".
- **Order of events.** Core's Amendment 2026-10-20 (P17) was Core's reply to ADR-0020's request (P16). Six days later ADR-0033 superseded in part the ADR-0020 decision that the reply answered. ADR-0033 has no "Requests to core" section and does not cite Core's amendment.

## 2. Five aspects of authority

"silent" means the record read does not address the aspect.

### Charter records

| Aspect | ADR-0013 (2026-10-19) | ADR-0020 (2026-10-20) | ADR-0033 (2026-10-26) | ADR-0034, 0038, 0041, 0055 |
|---|---|---|---|---|
| A. Authority to select or change applicable governance | d3: "Only the user's explicit choice changes a deny-list." d5: "A required artifact cannot be deactivated." | Context: "Core owns the interview, and the config is written there." D5: "core sends its content only to register it (mode 1, D6) or after the operator chooses to overwrite." D6 also lets a client change the stored document through service writes. | Context: "The project owns it, and a hosted service must never change it on its own." d3: "an admin proposes, and the project's update is the acknowledgement." d7: "An upgrade never writes a project's active charter." | ADR-0034 d3 puts "the cross-project 'who is out of date' admin view" on the commercial side. Otherwise silent. |
| B. Responsibility for validating, composing, resolving | d6: "**Core, now:** the ledger, the deny-list, cascade [...] **This repository, once reads go through the API:** projection and resolution filtering" | Header: "The state moves to the service (D5)." *Who holds what* (P29): `required_*`, `locked`, available artifacts are "Derived from the packs". | d1: "The service-side copy is what the activation and resolution answers come from." d4: "the service resolves the active charter against that context." | ADR-0055 D1: the service answers "activation and cascade" and "the effective reads" from "its own Java domain". |
| C. The authoritative record of the Active Charter | d1: "One activation ledger is the single authority" (wording superseded in part) | D5: after routing, "the service's document is the one in force [...] When they differ, the service wins". "Until then, core's files are the authority" (divergence rule superseded in part) | d1: "The local `activation.yaml` is the source of truth." d3: "Local wins, visibly." No "until" or "after" clause. | ADR-0041: calls the service's state "the write-through activation copy of ADR-0033". |
| D. Physical persistence and deployment topology | d1: "A new activation ledger file in the project's charter directory" | D2: "The service stores activation documents in its own repository [...] It never reads a project's files." D12: "The contract becomes hosted-first before 1.0.0" | Negative consequence: "Two copies exist, and the cold-start check must be built in core and the service." | ADR-0034 d1: local and hosted options. ADR-0038: `activations/` under one configuration root. ADR-0041: container profile. |
| E. Consumption of applicable guidance | d6: the offering "does not serve an excluded element in context, resolution or the skill and command projections" | D7: effective reads are sub-resources of an activation. | d1 (as in row B). d8: "a notice with every activation answer". Positive consequence: "Offline work keeps a usable charter." | ADR-0034 d1: hosted "fails closed with a clear error (ADR-0011 decision 1 still holds)"; local "keeps working offline". |

### Core records

| Aspect | 2026-10-03-1 with amendments | 2026-10-19-1 with amendments | 2026-10-16-1, Amendment 2026-10-20 |
|---|---|---|---|
| A. Select or change | silent on who decides. Names the write path only (P11). | Decision 4: "Five paths, and no others, may change a `deactivated_<plural>` list", all of them `charter` CLI commands. Decision 6: a required id "exits non-zero [...] and records nothing". R8: "Core keeps its CLI verbs." | silent. It says "authoritative for activation" and does not say who may change a selection. |
| B. Validate, compose, resolve | Amendment 2026-10-19: "activation's own state logic stays in core"; the daemon "is limited to read operations". | Decision 2: "The effective set is computed once, in `charter.activation`." Amendment: "Core keeps its semantics", with the difference "settled before the remote cutover". | "Until then [...] an anti-corruption layer maps its content onto the contract". After the cutover: silent on who computes. |
| C. Authoritative record | Second Amendment 2026-10-19: activation state "is read from and written to `.kittify/charter/activation.yaml`". | Decision 1: that file "is the single authority for activation". R2: after the cutover "the charter service is authoritative and core's file is the mapped local copy." | "the charter service is authoritative for activation, and core's activation ledger [...] is the mapped local copy. Until then the activation ledger stays core's authority" |
| D. Persistence and topology | "The service is local-only." One service "per worktree [...] on loopback". No hosted option recorded. | Decision 1: git-tracked; "an optional tracked member of the charter bundle and an optional member of its content hash". | silent on storage. "remote cutover" is not defined in the amendment. |
| E. Consumption | Amendment 2026-10-19: "every charter read (action context, the active charter, profile resolution, doctrine lookups) crosses the seam, and the seam fails closed." "There is no Python fallback and no cached last-good answer." | Decision 2: "Core readers reach it through the `PackContext.admits` and `effective_ids` accessors". | silent. |

## 3. Do they contradict?

**A. Authority to select or change: agree, with one record silent.** Every record that speaks gives the choice to the project or its user. Charter ADR-0033 adds that a hosted side never changes it. Core's 2026-10-16-1 amendment uses "authoritative" and is silent on who may change a selection. Nothing read gives the service the power to choose a project's governance. One open edge: ADR-0020 D5's "the service wins and core fetches again" could overwrite a local choice; that sentence is the part ADR-0033 superseded, and Core's own amendments never repeated it.

**B. Validating, composing, resolving: address different times, with one stale clause inside Core.** For the present, Core's records say Core computes the effective set. For the state after routing, Charter's ADR-0020, 0033 and 0055 say the service answers. These do not conflict across the two repositories. Two things remain. First, Core's 2026-10-03-1 Amendment 2026-10-19 still reads "activation's own state logic stays in core" and "limited to read operations". Charter withdrew its matching clause (ADR-0010 d2) one day later through ADR-0020. Core did not amend that record; the later change sits in a different Core record. Second, the rules differ on one point that both sides log: whether a required artifact is always in force under an explicit allow list (P19).

**C. The authoritative record: agree for the present; genuinely contradict in words for the state after routing.**

- *Present, before activation routes to the service.* Agree. Core: "Until then the activation ledger stays core's authority". Charter ADR-0020 D5: "Until then, core's files are the authority". ADR-0033 says the local file is the source of truth.
- *After routing.* Core says "the charter service is authoritative for activation, and core's activation ledger [...] is the mapped local copy". Charter ADR-0033 says "The local `activation.yaml` is the source of truth" and "The service holds a written-through copy" (its supersession note). Each record calls the other side's store the copy. That is a contradiction in the words chosen.
- *How far the contradiction reaches.* Both records agree that two copies exist after routing. Both agree the service's copy is what answers come from (ADR-0033 d1, third sentence). What they are opposed on is which copy prevails when the two differ. ADR-0033 d3 states a rule: local wins, on a cold start, visibly. Core's amendment states no divergence rule of its own. The only "service wins" rule is ADR-0020 D5, which Core's amendment was written to accept (P16) and which Charter then superseded in part. Whether Core's word "authoritative" was meant to carry that rule is not stated in Core's record.
- *Scope.* ADR-0033 does not limit d1 to the hosted option, though its stated reason is about a hosted service. Core's amendment says "remote cutover" and names no deployment option. ADR-0033 d3 covers a cold start only; neither record states a rule for a difference found at another moment.
- *Object.* ADR-0033 says the local `activation.yaml` "names the offering packs it builds on, by id and version" (d6). Core's record says its ledger does not hold packs (`contract_document_scope`). ADR-0033 gives no file path. Whether ADR-0033's "local `activation.yaml`" is Core's ledger file, or a fuller local document, is not stated.

**D. Persistence and topology: agree on persistence; contradict on topology, and the contradiction is declared by a record.** On persistence each side describes its own store, and both stores can exist together. On topology, Core's 2026-10-03-1 says "The service is local-only", on loopback, per worktree. Charter ADR-0034 allows a hosted endpoint. ADR-0034 itself says: "Core's ADR and its seam disagree with this record until core amends them." No such Core amendment was found. Separately, Core's "limited to read operations" (P10) does not fit a service that stores and changes activation documents (ADR-0020 D6, ADR-0038 amendment) or receives a write-through (ADR-0033 d1).

**E. Consumption: agree.** After routing, readers get answers from the service and the seam fails closed (ADR-0011 d1, ADR-0034 d1, Core 2026-10-03-1 amendment). Before routing, Core's readers use Core's own computation. One tension inside Charter: ADR-0033 lists "Offline work keeps a usable charter" while ADR-0011 d1 allows "no cached last-good answer"; ADR-0034 places offline work in the local option only. That is a question of scope, not a cross-repository conflict.

**Summary versus record.** Core's `CLAUDE.md` says, twice: "after the charter contract's 1.0.0 remote cutover the charter service is authoritative for activation and the activation ledger is its mapped local copy". Differences from the record it cites:

- It leaves out the record's next sentence, "Until then the activation ledger stays core's authority". Its *Activation Ledger* section does describe the ledger as the one file in use today, so the present state is covered elsewhere in the summary.
- It writes "its mapped local copy"; the record writes "the mapped local copy".
- In the same paragraph it says "the service is a CLI-started, read-only, loopback, per-worktree daemon". The record says the same (P10). The summary therefore carries the same internal tension as the records in aspect B and D.
- It does not mention ADR-0033 or ADR-0034. Neither do the Core records.

Rosetta R4 (D8) read the conflict from this summary and states it did not read the Core ADR itself. The time clause "Until then" is therefore absent from R4's account. R5 quotes the R2 wording and reports it as the intended state after cutover.

## 4. Consequences

Stated as what follows from each reading. "Reading L" is ADR-0033 as written (local file is the source of truth, service holds a written-through copy). "Reading S" is Core's Amendment 2026-10-20 read together with ADR-0020 D5 as first written (service is the record after routing, the local file is what was last fetched).

**(a) A standalone Charter user (a client of the service with no Core).**

- Under ADR-0020 D2 the service stores the activation document and "never reads a project's files". A client that keeps no local file has one record only: the stored document. Reading L and Reading S then describe the same thing for that client.
- Reading L speaks of "the CLI" and a "local `activation.yaml`". It follows that a client wanting the guarantees of ADR-0033 (cold-start check, visible difference, opt-in upgrade as acknowledgement) must keep a local file and run that check itself. Which client that is, outside Core, is not stated.
- Under Reading L with a hosted service, a team admin cannot change a project's charter centrally; the admin proposes and each project re-registers. Under Reading S a change made at the service becomes the project's charter when the client next fetches.

**(b) The existing Core.**

- Today nothing changes under either reading. All records agree that Core's ledger is the authority until activation routes to the service. By the Charter roadmap as read, contract 0.1.0 is uncut, so the 1.0.0 cutover the records refer to has not been recorded as reached.
- Core's ledger is git-tracked and part of the charter bundle hash. Under Reading L it stays the record that travels with the commit. Under Reading S a git checkout, branch switch or merge can make the file differ from the service's document, and the file is then the side that gets replaced.
- Under Reading L, Core must build the write-through and the cold-start check ("must be built in core and the service"). No Core record plans this.
- Under Reading S, Core must build fetch-and-map-back, which Core's amendment names as "the mapped local copy".
- Under both, Core's 2026-10-03-1 text ("local-only", "limited to read operations", "activation's own state logic stays in core") describes a service that neither reading uses for activation.

**(c) A future integration.**

- Both readings need two stores kept in step and a mapping between Core's keys and `ActivationConfig`. They differ in the direction of repair when the stores differ.
- Under Reading L, offline work and per-branch charters follow from the file in the checkout; a stale local file can replace an admin's proposal (ADR-0033 names this risk).
- Under Reading S, a single shared answer for a team follows from the service; a project can receive a change it did not make (ADR-0033 names this as the reason it was not chosen).
- ADR-0020 D2 keys a document by an opaque id that may stand for "one project, one branch of a project, or one worktree". ADR-0033 d4 says "One active charter per project". An integration has to pick what one id stands for; the choice changes what "divergence" means on a branch switch.
- Under either reading the integration meets the logged rule differences (P19, and Core's `--preset X --force`), which Core's record says are "settled before the remote cutover".

## 5. What is not decided by any record read

1. What "authoritative" means in Core's Amendment 2026-10-20: the copy that answers reads, the copy that prevails on a difference, or both.
2. Whether Core accepts ADR-0033. No Core record cites it.
3. Which side prevails when the two copies differ at a moment other than a cold start.
4. Whether ADR-0033 d1 applies to the local deployment option, the hosted one, or both.
5. Whether ADR-0033's "local `activation.yaml`" is Core's ledger file as it is today, given that Core's ledger does not hold packs or pack versions.
6. Who holds the local file and runs the cold-start check for a client that is not Core.
7. What "1.0.0 remote cutover" covers: the contract version, the routing of activation operations, or a hosted deployment.
8. How the admin "proposes" (ADR-0033 d3). ADR-0033 d9 leaves the operations "to later records".
9. Whether Core's service boundary text ("local-only", "limited to read operations") still stands. ADR-0034 records that an amendment is owed; none was found.
10. What one `activationId` stands for in Core (project, branch or worktree).
11. Whether the service's copy is needed at all when a client is offline on the local option, given fail closed with "no cached last-good answer".

## 6. Not verified

- No service or CLI was run. Every statement about the Charter service is from its records.
- Whether the write-through, the cold-start check or any routing of activation exists in code on either side. Not inspected.
- Whether the 1.0.0 contract or the cutover has happened. Only the Charter roadmap text was read ("Contract `0.1.0` is still uncut").
- Charter records later than those named were only searched for the phrases "source of truth", "write-through", "local wins" and "service wins", and for citations of ADR-0033. ADR-0048, 0053, 0059 and 0061 cite ADR-0033; they were not read in full. A later Charter ruling on this point could exist under other words.
- Core records other than the three named were searched only for "ADR-0033" and "ADR-0034". Core's architecture page `activation-ledger-and-charter-contract.md` (dated 2026-10-20) was read in part; it restates ADR-0020 D5 as "core's file is a fetched copy" and marks ADR-0020 as Proposed at that date.
- The "concept session of 2026-10-26" working notes that ADR-0033 and ADR-0034 cite were not read.
- Core's "response of 2026-10-20" cited by ADR-0020 (spec-kitty#6518) was not read; only the two Core amendments that record it.
- The operator ruling of 2026-11-16 mentioned in a Core reconnaissance report (logic given to the Charter repository) was not found as a record and was not examined.
