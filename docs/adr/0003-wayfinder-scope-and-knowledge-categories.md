---
title: "ADR-0003: Wayfinder's scope and knowledge categories"
description: "Proposed - Wayfinder's scope as ruled on 2026-11-29, and a proposal to replace ADR-0001 §4's perspectives with three knowledge categories; the rest stands."
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: ADR
kind: ADR
tags: [scope, authority, knowledge-lifecycle, proposal]
related:
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - context/architect-response-2026-11-29-strategic-design
  - context/vision
  - plans/open-decisions
  - architecture/observed-implementation
---

# ADR-0003: Wayfinder's scope and knowledge categories

## Status

Proposed. Not approved. It decides nothing by itself: the Architect accepts or
rejects it under
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2. Until
then ADR-0001 §4 applies unchanged.

## Context

Accepted [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)
§4 lets a page state in its opening note which of three perspectives it takes:
approved current architecture, intended architecture, or observed
implementation, the last "maintained as evidence, never approved as design".
[D-03](../plans/open-decisions.md#d-03-scope-of-approved-current-architecture)
asked whether Wayfinder holds descriptions of components as built.

On 2026-11-29 the Architect ruled on Wayfinder's scope
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 4):

> Wayfinder describes the intended architecture, its quality attributes,
> invariants, guarantees, and design direction.
>
> It is not a repository for comprehensive descriptions of existing
> implementations.
>
> Distinguish between:
>
> - Ratified architectural intent currently in force.
> - Candidate architectural intent under development.
> - Historical observations and implementation evidence.
>
> The first two belong in Wayfinder.
>
> Historical observations and implementation descriptions belong in
> investigation records or the relevant component repositories. Wayfinder may
> reference them where useful for provenance or rationale.
>
> Reconcile the documentation with this direction. Where the accepted ADR-0001
> requires a semantic amendment, propose an appropriate superseding decision
> rather than silently editing its meaning.

The ruling changes the meaning of ADR-0001 §4: "observed implementation" is no
longer a perspective a Wayfinder page takes, and implementation descriptions no
longer belong in Wayfinder. ADR-0001 is accepted and immutable, so this record
proposes the superseding decision the ruling asks for. Ruling C-01 of the same
response keeps "the existing governance meaning of perspective pending any
formal revision of ADR-0001"; this record is that formal revision, proposed.

## Decision (proposed)

1. **Scope.** Wayfinder describes the intended architecture, its quality
   attributes, invariants, guarantees and design direction. It is not a
   repository for comprehensive descriptions of existing implementations.
2. **Three knowledge categories.** The proposal put to the Architect is that
   the three categories the ruling distinguishes replace the three perspectives
   of ADR-0001 §4:

   | Category | Belongs |
   |---|---|
   | Ratified architectural intent currently in force | In Wayfinder |
   | Candidate architectural intent under development | In Wayfinder |
   | Historical observations and implementation evidence | In investigation records or the relevant component repositories; Wayfinder may reference them where useful for provenance or rationale |

   The ruling asks to "Distinguish between" the three categories; it does not
   say that they replace the perspectives. That is this record's proposal, and
   the Architect may prefer one of the
   [other options](#options-for-the-architect).
3. **What it would replace in ADR-0001**, and nothing else:
   - In §4, the heading "Perspective and approval state are separate", which
     names the perspectives.
   - In §4, the sentences "A page states **what it describes** in its opening
     note, and its metadata states **whether it is approved**. The two combine:
     a page can describe intended architecture and still be a proposal.",
     where "what it describes" is a perspective and "intended architecture" is
     one.
   - In §4, the table headed "Perspective (opening note) | Describes", with its
     three rows "Approved current architecture | The authorised present
     baseline", "Intended architecture | The desired structure and its
     evolution" and "Observed implementation | Evidence of how the system is
     built and behaves; maintained as evidence, never approved as design".
   - In §4, in the closing paragraph "Which pages that hold no architectural
     knowledge (observed implementation, operations, changelog, source records)
     may be `active`, and on what act, is open", the item "observed
     implementation".
   - In Context, the clause "three perspectives stay distinct (approved current
     architecture, intended architecture and observed implementation)".
   - In Consequences, the sentence "The three perspectives, and the approval
     state, are distinguishable on every page (§4)."
4. **Everything else in ADR-0001 stands**: the Architect role (§1), the single
   recorded approval act (§2), what never confers authority (§3); in §4, the
   table of approval states ("Approval state | Marked by", with its rows
   Proposed, Approved, Withdrawn and Retired) and the rest of the closing
   paragraph, whose question stays open under D-12; the lifecycle (§5),
   identifiers and provenance (§6), issues and proposals (§7), deviations (§8),
   and the open points it hands to D-12.

## Consequences

### Positive

- Wayfinder's scope is stated in one accepted place, in the Architect's words.
- Implementation evidence keeps its home in the investigation and the component
  repositories, cited by path and revision, and is not duplicated here.

### Negative

- Pages whose opening notes say "Perspective: intended architecture" or
  "observed implementation" would need their notes revised to name a category.
  That is editorial work after acceptance, not part of this record.
- The page that described the existing implementation is reduced to
  [pointers](../architecture/observed-implementation.md); content that readers
  used there is now read in the investigation itself.

### Risks

Open points this record does not settle, for the Architect:

- **Category and approval state.** "Ratified" and "candidate" coincide with the
  approval states Approved and Proposed of ADR-0001 §4. Whether the opening note
  then needs to state a category at all, beyond the approval state in the
  metadata, is not decided here.
- **Deviations.** ADR-0001 §8 defines a deviation as a difference between an
  approved expectation and "observed implementation". This record leaves §8
  unchanged; whether its wording needs revision now that implementation
  evidence lives outside Wayfinder is not decided here.
- **Recording a partial supersession.** ADR-0001 would stay accepted except for
  the sentences above. How ADR-0001 points to this record, for example by a
  recorded editorial correction, is for the Architect.

## Alternatives considered

### Edit ADR-0001 §4 in place

Not proposed: ADR-0001 is accepted and immutable, and the ruling asks for a
superseding decision "rather than silently editing its meaning".

### Options for the Architect

The ruling asks for "an appropriate superseding decision" where ADR-0001
"requires a semantic amendment". It does not say which amendment. Three
options, listed without preference; the choice is the Architect's:

- **Replace the perspectives with the three categories.** The decision above.
- **Amend the wording only.** Keep the perspectives of §4 and revise the words
  the scope ruling affects, for example by removing "Observed implementation"
  as a perspective a Wayfinder page takes.
- **Leave §4 as it is and add the scope statement.** Record decision 1, the
  scope, as a decision of its own, and leave the perspectives unchanged.

## References

- The Architect's
  [response](../context/architect-response-2026-11-29-strategic-design.md) of
  2026-11-29, section 4 (scope) and section 3, ruling C-01.
- [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §4.
- [D-03](../plans/open-decisions.md#d-03-scope-of-approved-current-architecture).
- [Historical implementation evidence](../architecture/observed-implementation.md).
