---
title: "Hidden Treasure: evolutionary options"
description: Decision-support options for preserving existing capital and improving the architecture, as independent slices with dependencies, risks and decision points.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, evolutionary-assessment, options, legacy]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
  - handbook/evolutionary-assessment
  - plans/research-programme
---

# Hidden Treasure: evolutionary options

> [!WARNING]
> **Research evidence and recommendations. Not guidance, not architecture,
> not a decision, not an implementation instruction.** Every option below is
> decision support for the Architect. None is ratified, none is commissioned,
> and none changes the authority of Operation Legacy, Decalcification, the
> release work or the approved upgrade-floor decision. An option that touches
> a supported guarantee says so.

This is deliverable E of the
[commission](../../context/architect-direction-2026-12-11-hidden-treasure.md).
It uses the seven alternatives of the handbook's
[evolutionary assessment](../../handbook/evolutionary-assessment.md): retain,
adapt, compose, extract, replace, introduce, retire. No alternative is
preferred in advance. The findings the options answer are on the
[capability assessment](./capability-assessment.md); the evidence is on the
pages it links.

## What the evidence supports before any option

Three statements frame the options. Each is an interpretation of the
evidence, not a decision.

1. **The durable capital is knowledge and guarantees, and much of it is
   already written down.** Transition legality with audited override;
   replayable history; an approval that names the commit review saw; proof
   before destruction; exact-path commits to a declared destination;
   compare-and-swap rollback from a record; refusal with a named remedy;
   pack pins with digests; the Events diary contract and its fixtures. These
   are stated in Core's and Events' own decision records. Tests for them
   exist; those for landing, rollback and the destructive guard were not
   run by this investigation. Earlier research found that most guarantees
   that broke had not been written down before the incident [H]. What is
   missing is more often a decision about the arrangement that carries
   them.
2. **Liabilities come in two kinds.** A *stock* of accumulated liabilities
   (dead modules, spent ledgers, superseded migrations, stale texts) is what
   Decalcification removes, and it is removing it quickly. *Flows* are
   mechanisms that keep producing liabilities. The
   [remediation line](./remediation-relationship.md) looked at seven. It
   read five as still running: fix, probe, residual, fix; a second
   mechanism added without retiring the first; amendments accumulating on
   one decision record (evidence dated late October); shrink-only ledgers
   as the only layering control; and version labels that misstate what they
   govern. One, gate proliferation, reversed for a day with its generating
   rule unchanged. One, refusal-code growth, was flat. A one-day window
   cannot tell a slowed flow from a quiet day. Removing stock does not stop
   a flow.
3. **Some things are absent and cannot be reached by removal.** Decision
   authority, shared work semantics for direct work, and an Objective above
   a Mission are not in the code.

So the useful question for each option is: does it preserve a named
guarantee, does it stop a flow, or does it supply something absent? An
option that only moves stock is Decalcification's work already.

## Options by finding

### 1. The guarantees are named in many places and inherited nowhere

*Finding.* Wayfinder says existing supported guarantees stay binding and
does not say which. Core states them across decision records, tests and
refusal codes, mixed with tests that pin the current arrangement.

| Alternative | What it means here | Benefit | Cost and risk |
|---|---|---|---|
| **Retain** as is | The guarantees stay where they are stated. | No work. | A successor arrangement, or a simplification, cannot tell a guarantee from an arrangement detail. The remediation line saw this: a check made in order to delete a refusal found a data-loss path instead. |
| **Extract** the statements | One short, optional illustration in Wayfinder: each guarantee in a sentence, the beneficiary, the path it is qualified on, and the existing reproduction that demonstrates it. Around a dozen, not a census. | Gives "preserve the guarantee, not the implementation" an object. Lets a guarantee test be told from an arrangement test when one is reused. Costs documentation only. | It could grow into a list kept for its own sake. It is worth having only for guarantees that an incident or a ruling has already made consequential. |

**Reading [Rec].** The evidence would favour extracting, small. The
carry-forward assets from the release work are this shape already: a
red-first reproduction and a sentence. Candidates named by two lines that
did not share material, and by the Legacy researcher's own judgement [R],
are listed on the
[debrief](./README.md#capital-worth-carrying-forward).

### 2. Coordination records live on the branches that carry the product

*Finding.* Status and planning records are tracked files on code branches.
Four topologies, three status read doors, two write shells, the size of
incorporation and the role asymmetries Switchyard found are read [I] as
following from that. It is a single-lineage explanation, not a demonstrated
cause.
The arrangement also buys something: one commit covers a contribution and
its record, so the two cannot diverge.

| Alternative | What it means here | Benefit | Cost and risk |
|---|---|---|---|
| **Retain** four topologies | Record the asymmetries as documented behaviour (Switchyard AD-2 option b). | No guarantee changes. | The Legacy researcher judges that per-topology mechanisms keep growing [R]; fixes add tests that encode the role table. |
| **Adapt**: converge on two | `single_branch`, and lanes with a coordination reference. Coordination is then never the Target (AD-2 option a). | Removes one whole family of refusals and the protected-target gap. Bounded. | Retiring a topology is a support-policy change; existing Missions need a defined path. |
| **Extract** the coordination record | Coordination records get their own destination in every arrangement, resolved through one authority, separate from where the product is incorporated (AD-2 option c with AD-3). | Would remove the suspected cause. Makes the placement roles real. Addresses review-signal preservation (D-19). | Gives up single-commit atomicity between contribution and record. Partial success across two destinations then becomes the normal case and must be made intelligible (UJ-17). This is the largest change on this page. |
| **Replace** git as the coordination store | A different store for coordination. | Storage independence (D-16, UJ-14). | No evidence of demand within the four repositories. A version-control abstraction with one backend had no consumer and was removed. Not supported by the evidence now. |

**Reading [Rec].** This is an Architect decision with a real trade:
atomicity against separation. The evidence does not choose. It does suggest
that the adapt option is reachable now, and that the extract option would
be safer with incorporation's guarantees named first, because they are the
ones at stake. Nothing here asks the release work to
wait.

### 3. Direct work and coordinated work share no work semantics

*Finding.* An Op has a start, an end and an outcome. A Mission's Work
Package has claim, review, dependency and acceptance. No committed Op
carries a Mission or Work Package reference, though the record model
permits one. Op records outnumber Missions in Core's own records; whether
that makes direct invocation the main path is interpretation [I].

| Alternative | What it means here | Benefit | Cost and risk |
|---|---|---|---|
| **Retain** two models | Direct work stays light by having nothing. | Simple work stays simple (D-01). | The direction's central idea, an Undertaking independent of its arrangement, has no realisation. Work that outgrows an Op restarts. |
| **Compose** | Let an Op record refer to the piece of work it serves, and let a piece of work exist with no Mission around it. The Op trail and the status log both exist and are both adequate; the composition is a reference and a small floor (identity, attempt attribution, ending, whether a result was accepted). | Uses two adequate capabilities as they are. Makes "elaborate later" a matter of adding records, not starting again. | Needs the Architect's reading of Work Package equivalence: which properties are the floor. Risk of the floor growing until direct work is no longer light. |
| **Introduce** a new work model | Design shared work semantics afresh. | Clean. | Discards two mechanisms with heavy real use, without evidence that they are inadequate. |

**Reading [Rec].** The evidence would favour composing. It is the smallest change that tests the direction
against practice, and it would show quickly whether an arrangement-independent
floor is real or a slogan. The floor is the open decision.

### 4. Identity and authority are asserted, not established

*Finding.* Reviewer independence compares caller-supplied strings. Approval,
acceptance, decision resolution and governance activation record an asserted
name or nothing.

| Alternative | What it means here | Benefit | Cost and risk |
|---|---|---|---|
| **Retain**, and say so | Keep the records. State the guarantee as what it is: roles are recorded and a rule compares them; nothing verifies who acted. | Free. States explicitly what is already true: Core's own module says auditability, not unforgeability. | The gap stays. |
| **Adapt** the rule | Tighten the comparison (for example, the same tool family is the same actor). | Closes the cheapest bypass. | Still asserted. A proxy improved is still a proxy. |
| **Introduce** an authority model | Represent who may decide what, and bind an act to an identity the tool can verify. The Events authority vocabulary and decision identifiers are the nearest existing material. | Supplies what is absent. | Depends on the open accountability topic. Building before that decision risks a mechanism in search of a meaning. |

**Reading [Rec].** The evidence would favour retaining and saying so.
Introducing would be better placed after the Architect decides who answers
for an Undertaking. The Legacy researcher lists review independence among
the things to preserve [R]. This is the clearest case of a
question evidence cannot settle.

### 5. Several meanings are held in more than one copy

*Finding.* The lane state machine exists in three places, ordering keys in
five, activation in two models, Mission Type definition across eight
surfaces, override permission in two vocabularies. In Charter and Events the
second copy is usually a corrected design that nothing runs.

| Alternative | What it means here | Benefit | Cost and risk |
|---|---|---|---|
| **Retain** both copies | The strangler continues. | No decision needed. | Design surface doubles; open packs has already moved to the shape Core cannot read; simplifying Core's copy in its present shape moves away from the Charter model. |
| **Decide the record**, per meaning | For each multiply-held meaning, name which copy is authoritative today and which is design knowledge. Five decisions, no code. | Stops remediation and contract work pulling apart. Tells every later option what "adapt to the contract" means. | Forces a position on the Charter service's standing. |
| **Replace** Core's copy with the service | Adopt the Charter service on Core's runtime path. | One model. | A migration, not a simplification. 111 recorded deliberate differences to resolve. Not supported until a pinned release exists. |
| **Retire** the unrun copy | Treat the unconsumed designs as recorded knowledge and stop extending them. | Stops surface growth. | Loses corrected designs (refusal in place of silent fallback, a transitive order, fail-closed guards). |

**Reading [Rec].** The evidence would favour deciding the record first. It
is cheap and it is the Architect's. The review reads ADR-0004's target as
not yet described; applying the record would seem to need it.

### 6. Mechanisms that are able but not qualified

*Finding.* Governance resolution does not narrow by default. The glossary
integrity gate has no production caller. The destructive-operation
obligations bind one removal path. Core writes none of the Events envelope's
causation fields.

**Options.** Each is a bounded experiment that would turn "able" into
evidence one way or the other. The first three were proposed by the
governance and events line; the fourth is added by this synthesis:

- whether the action graph's own scope makes a usable default for governance
  on a fresh project;
- whether the glossary gate can be attached to one step;
- whether Core can emit one registered event type beside its present rows
  and still reduce;
- which of the remaining removal paths meet the obligations already.

**Reading [Rec].** The evidence would favour adapting by experiment. These are the cheapest items on the page
and none needs an architectural decision. They are not commissioned here.

### 7. Incorporation has two executors with different guarantees

*Finding.* The orchestrator API sequences its own landing, defaults to merge
where the CLI squashes, and has no rollback.

| Alternative | Benefit | Cost and risk |
|---|---|---|
| **Retain** | None needed now. | An external caller gets weaker guarantees than an operator, undocumented. |
| **Adapt**: one executor behind both doors | The guarantees become properties of landing, not of a door. | Touches the external contract, whose version moved four times in the thirteen days to 28 November [H]. |
| **Retire** the second door's landing verb | Smallest surface. | Removes supported behaviour; a support decision. |

**Reading [Rec].** Within existing remediation authority to judge. It is listed
because it is a place where "preserve the guarantee" is not yet true of a
supported path.

### 8. Groupings that apply one lifetime rule to unlike things

*Finding.* Migrations, `doctor`, `meta.json`, pack artefact kinds and
directives each group by mechanism. The harm appears where one rule about
lifetime, authority or mutability covers the whole group.

| Alternative | What it means here |
|---|---|
| **Retain** the groupings, **adapt** the rule | Keep one mechanism; let members declare what sets their lifetime. For migrations, the reasons twelve below-floor members are kept (on the unmerged floor branch) would be recorded on the members and not in a commit message. For pack kinds, the update rule would differ for advice and for a running step definition, as a Charter decision record already begins to do. |
| **Extract** by purpose | Provisioning and repair leave the migration mechanism; record repair leaves `doctor`. |

**Reading [Rec].** The evidence would favour adapting the rule where a consequence is shown, and leaving the harmless
groupings alone. The operator has ruled the migration finding is not a work
item, and this page does not reopen that. The observation for the Architect
is narrower than the original finding: grouping by mechanism is fine;
*one rule for the group* is what to look for.

## What the probes add to the options

The executed probes ([operational evidence](./operational-evidence.md))
change the weight of three options. Each is [X] on one topology and one
clone, and [I] as a bearing on an option.

- **Option 2, extract.** The event log has no protection of its own against
  being shortened; git history is its integrity layer. An arrangement that
  moves coordination records away from the product tree must replace what
  git now provides, or say that completeness is not guaranteed. This raises
  the cost of extraction and of any non-git store.
- **Options 2 and 7.** Enforcement is concentrated at landing: independence,
  continued need and out-of-scope conflict are all learned there. Any
  option that splits or duplicates landing has to carry every one of those
  checks with it. This strengthens the case for naming the guarantees first.
- **Option 4.** After a takeover the snapshot and the gates gave different
  answers to "who implemented this", and a force passed the earlier gate.
  Saying plainly what independence means today is the cheap part; the
  probe shows it is also needed.

## Slices that stand on their own

The commission asks for slices that deliver something useful independently.
These are ordered by how little they depend on, not by priority.

| Slice | Delivers | Depends on | Touches a supported guarantee? |
|---|---|---|---|
| **A. Name the guarantees** (option 1) | An object for "preserve the guarantee". | Nothing. Documentation in Wayfinder. | No. |
| **B. Decide the record** (option 5) | A defined meaning for "Core adapts to the contract". | Architect decisions only. | No. |
| **C. Qualification experiments** (option 6) | Evidence on four able-but-unqualified mechanisms. | Nothing. Isolated. | No. |
| **D. Say what independence is** (option 4, retain) | An explicit statement of what the rule does and does not establish. | Nothing. | No. |
| **E. A floor for direct work** (option 3) | The first realisation of "independent of arrangement". | The Work Package equivalence decision. | No; it adds. |
| **F. One landing executor** (option 7) | Equal guarantees on both doors. | Remediation's own judgement; the external contract. | It strengthens one path. |
| **G. Two topologies** (option 2, adapt) | Coordination is never the Target. | Switchyard AD-2; a path for existing Missions. | **Yes**: retires supported topologies. |
| **H. A destination for coordination records** (option 2, extract) | The placement roles made real. | A and G; the atomicity trade decided. | **Yes**: changes what one commit guarantees. |
| **I. An authority model** (option 4, introduce) | What is absent. | The accountability decision. | No; it adds. |

```mermaid
flowchart LR
    A["A. Name the guarantees"] --> H["H. Destination for coordination records"]
    A --> F["F. One landing executor"]
    B["B. Decide the record"] --> E["E. Floor for direct work"]
    C["C. Qualification experiments"]
    D["D. Say what independence is"] --> I["I. Authority model"]
    G["G. Two topologies"] --> H
    WPE["Decision: Work Package equivalence"] --> E
    ACC["Decision: accountability"] --> I
    ATO["Decision: atomicity or separation"] --> H
```

*Dependencies between slices. A, B, C and D depend on nothing. Rounded
decisions are the Architect's. Proposed here.*

There is no single transformation in this picture. A, B, C and D can each
be done alone and are worth having if nothing else follows.

## Legacy remediation and Wayfinder realisation

The second working hypothesis is that the two directions may converge. The
evidence says: partly, unevenly, and not by default.

```mermaid
flowchart TB
    subgraph REM["Remediation, as observed at the pin"]
        R1["Gates judged by purpose; proxies retired"]
        R2["Dead code and spent ledgers removed"]
        R3["Red-first reproductions and named guarantees"]
        R4["Ledger, not version, as upgrade authority"]
        R5["Correct fixes inside topology-specific helpers"]
        R6["Floor pruning without regrouping"]
    end
    subgraph WF["Wayfinder direction"]
        W1["Purpose before proxy"]
        W2["Preserve the guarantee, not the implementation"]
        W3["Evidence is not present applicability"]
        W4["Placement roles independent of topology"]
        W5["Lifetimes governed independently"]
    end
    R1 --> W1
    R3 --> W2
    R4 --> W3
    R2 -. "neutral" .- W2
    R5 -. "accumulates in the current shape" .- W4
    R6 -. "leaves the grouping in place" .- W5
```

*Solid arrows: remediation that moves toward the direction. Dotted lines:
remediation that is neutral or that invests in an arrangement the direction
would change. Proposed here, from the
[remediation line](./remediation-relationship.md).*

What the evidence supports [I]:

- **Partial: real in the assurance estate, not under way in the product
  core.** The edges of the migration mechanism also moved. The install and
  ledger changes arrived there from concrete defects, without reference to
  Wayfinder; the gate retirements came from a commissioned runner.
- **Not convergent:** placement, topology and resolution. No file carrying
  that structure changed between Switchyard's pin and this one. The
  simplifications that would change it were declined or escalated
  [H, relayed; I]: too large, colliding with open work, or a decision in
  disguise. Two declines were correct by the intended architecture, so
  declining is not uniformly entrenchment.
- **Mostly not wasted:** the fixes that accumulate in the current shape
  leave reproductions and named guarantees, which carry forward. Their
  *placement* inside topology-specific helpers, and tests that pin refusal
  text, would not.
- **A caution on vocabulary:** "preserve the guarantee" and "purpose and
  lifetime" come from the one authority that commissions both sides.
  Agreement in words is not independent evidence of agreement in direction.

What would make convergence real, as options and not commissions:

- Slice A gives both sides the same list of guarantees.
- Slice B would tell the Architect and any later work which copy is the
  record.
- A decision on Switchyard AD-1 to AD-4 (landed, topology set, record
  placement, layering) is what the non-convergent core is waiting for.
  Bounded simplification has shown where it stops: at a duplicate pair whose
  members have diverged in meaning. Those are decisions.

What would make it worse: treating the two as one programme. They have
different authority, objectives and lifetimes, and the release work and
other independent activities "need not wait for completion of the Wayfinder
design conversations" (the
[baseline direction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md),
section 5). Nothing found here argues against that instruction.

## What is not proposed

- No rewrite, and no replacement of any adequate capability.
- No reuse quota and no deletion target.
- No new gate, census or compliance mechanism. Slice A is a short optional
  illustration, not something to keep complete.
- No change to the upgrade floor, to release qualification or to any active
  commission.
- No option that withdraws a supported guarantee without saying so and
  referring it to the Architect (G and H).

## Limits

- Costs are stated qualitatively. No option was sized.
- The options rest on one day of code evidence and four days of history for
  the flows. A flow that looks unslowed may be quiet for other reasons.
- Slices E, H and I depend on decisions that could make them unnecessary.
