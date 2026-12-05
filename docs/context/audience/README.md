---
title: Audiences
description: The reader personas Wayfinder writes for - who they are, what they want from the knowledge base, and what they are accountable for.
doc_status: draft
updated: 2026-12-05T00:00:00Z
type: Context
kind: Hub
related:
  - context
  - context/architect-interview-2026-12-04-wayfinder-charter
---

# Audiences

The personas below describe who Wayfinder is written for. A page can name its
intended readers in its `audience` metadata, by persona id, with a line of
guidance for that reader. The Architect chose this mechanism on 5 December 2026
([answer 10](../architect-interview-2026-12-04-wayfinder-charter.md)): "The
purpose of audience metadata is to make knowledge more accessible and useful.
Its presence alone is not evidence that a document serves its intended
audience."

| Persona | Who | Status |
|---|---|---|
| [The Innocent Bystander](./innocent-bystander.md) | A curious newcomer or prospective adopter, unfamiliar with Spec Kitty | Supplied by the Architect |
| [The Software Engineer](./software-engineer.md) | An engineer who builds or extends a Spec Kitty component | Draft, adapted from the writing pack |
| [The Architect (reader)](./architect.md) | A reader reasoning about structure, boundaries and trade-offs | Draft |
| [The Kitty Maintainer](./kitty-maintainer.md) | A maintainer of a Spec Kitty component or pack | Draft |

## Personas are not profiles or roles

- **An audience persona** describes a *reader*: what they know, what they need
  and how they read.
- **A contributor or agent profile**, such as Charter's agent profiles, describes
  a *participant* doing work: their capabilities, scope and boundaries.
- **A governance role**, such as the Architect, carries *authority*
  ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

The same person may be a reader of several kinds, a contributor and a role
holder. None of these follows from the others: reading as an architect confers
no authority.

The collection is meant to stay small and to reflect Wayfinder's actual
readership.
