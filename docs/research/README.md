---
okf_version: "0.2"
title: Research evidence
description: Historical records and investigation findings about existing implementations. Pertinent evidence, kept apart from guidance - not architecture and not decisions.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Hub
agent:
  priority: 0.3
---

# Research evidence

> [!WARNING]
> **What we have observed. Not guidance, not architecture, not decisions.**
> This section holds historical records and investigation findings about
> existing implementations. They are pertinent, and they are kept clearly apart
> from guidance. Wayfinder describes the intended architecture
> ([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)); a research
> finding does not become architectural authority by being kept here. Nothing in this section is a requirement. "Draft" on these pages means
> unapproved; the records themselves are not edited. The section is kept in
> the repository and is not published on the documentation site (the
> Architect's decision of 2026-12-01).

## What this section is

- **Evidence that can inform design.** An existing implementation can reveal
  capabilities, constraints, failure modes and assumptions. It does not
  determine the intended model (see
  [reasoning and evidence](../handbook/reasoning-and-evidence.md)).
- **Evidence with stated limits.** Each body of research says what was and was
  not exercised and verified.
- **Records that are not revised.** They are kept as written and are not
  rewritten to follow later architectural decisions. Where a record is known
  to overstate, a note on it says so; the text stays.
- **Kept here by the Architect's direction** of 2026-12-01
  ([direction](../context/architect-direction-2026-12-01-research-placement.md)):
  pertinent, and clearly separated from guidance.

## Bodies of research

| Research | Asked | Kept |
|---|---|---|
| [Operation Rosetta](./operation-rosetta/README.md), 30 November 2026 | What can the existing Charter ecosystem express, where are its boundaries and what does it guarantee? | Here: synthesis, nine reports, verification; with the probe files; kept in the repository, not published on the site |
| Architecture recovery investigation, November 2026 | How is the existing Spec Kitty implementation built, and what can be recovered from it? | In the Spec Kitty core repository. See [historical implementation evidence](../architecture/observed-implementation.md). |

## Where guidance lives instead

| Looking for | Go to |
|---|---|
| How we design | The [design handbook](../handbook/README.md) |
| What we have designed (candidate) | [Architecture](../architecture/README.md) |
| What we have decided | [Decision records](../adr/README.md) |
