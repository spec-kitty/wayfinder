---
title: "Operation Crime Scene: the Operation Legacy reports as a reference"
description: Seven reports of Operation Legacy, the release-qualification effort for core 4.0, read against the Crime Scene findings - provenance, and why only derived parts are kept.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Hub
tags: [research, crime-scene, research-evidence, legacy]
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** Operation Legacy
> is earlier understanding. Its reports are not a source of truth for this
> dossier, and nothing they say was checked against the core repository here.
> Read the [evidence limitations](../README.md#evidence-limitations) first.

# The Operation Legacy reports as a reference

Operation Legacy is the release-qualification effort for the existing Spec
Kitty CLI (core) at version 4.0. Its reports were not available when the two
Crime Scene streams ran. The operator released them to this dossier on
8 December 2026, after the synthesis had been reviewed, with the instruction
to add the relevant parts as reference and to concentrate on what can be
derived from them.

## Pages

| Page | What it holds |
|---|---|
| [Legacy read against the findings](./legacy-correlation.md) | Each Legacy claim that bears on a Crime Scene finding, with a verdict: corroborates, contradicts, refines, or not covered. Also what Legacy says about the findings that an earlier relay had paraphrased |
| [The release plan, read with the findings](./legacy-release-plan.md) | The documented plan for the release candidate and the stable release: rulings, milestones, gates, the remediation batch, caveats. Then what the Crime Scene findings change about them, and where the plan's own checklist rests on a proxy |

## The seven reports

| Report | Dated | Core baseline | sha256 as received (first 12) | Bytes |
|---|---|---|---|---|
| L0, release assurance reconnaissance | 2026-11-29 | `d7daaf3f` | `a26df998a99c` | 99,060 |
| L1, integrity remediation and qualification preparation | 2026-11-30 | `5b8f2318` | `2db35a581e2b` | 66,911 |
| L2, ownership and remediation convergence | 2026-12-01 | `538f41cf` | `b6cfafddc53d` | 91,438 |
| Release cut assessment and execution plan | 2026-12-01 | `538f41cf` | `82247c816992` | 94,207 |
| rc9 remediation batch and qualification checklist | 2026-12-01 | `538f41cf` | `0c753a2ea99b` | 108,203 |
| Status reconciliation | 2026-12-07, 15:20 UTC | `5732ffdf`, `4081d4e9`, `8cb36ec2` | `19cc80cf7641` | 118,614 |
| Addendum to the status reconciliation | 2026-12-07, 17:40 UTC | `3c6bed45` | `41798d7204e1` | 28,983 |

The Crime Scene core stream read core at `f8affddd`, dated 7 December 2026 at
18:53 UTC. That is about an hour after the last Legacy observation. The first
five Legacy reports predate every issue and pull request numbered 7989 and
above.

**Provenance.** The Legacy researcher sent the seven files with a manifest.
Each file's hash was checked on receipt. Before sending, the researcher
replaced role designations in five places and changed nothing else. Citations
on these pages give the report and its line number in the file as received,
for example "L2 line 102".

**How they were read.** Three readers, subagents of the aggregating session,
each read two or three reports in full and compared them with the synthesis,
the core report and the core addendum. The aggregating session then searched the files for 87
quotations used on these pages; all were found, one after its capitalisation
was corrected. It did not read
the seven reports end to end. The readers ran nothing.

## Why the reports themselves are not kept here

The other research files in this dossier are kept whole. These are not, for
three reasons.

- **The operator's instruction** was to add the relevant parts and to focus
  on derived information.
- **Public suitability.** This repository is public. The reports contain a
  narrative of one work session with a person's verbatim messages, a personal
  login, session and tool identifiers, role designations inside file paths,
  and step-level detail of release-process weaknesses that were open when
  written. None of that is needed for what is derived here.
- **Size and purpose.** They are 600 KB of release-qualification working
  papers about one component. Wayfinder keeps research about architecture; it
  "approves no operational work" and is not an operational record store.

The reports stay with the Legacy researcher and the operator. Anyone who needs
to check a citation asks them for the file with the hash above.

## Limits specific to these pages

- **Second-hand extraction.** The verdicts were drawn by readers, then
  assembled here. A reader can miss a claim phrased in words it did not look
  for.
- **Different baselines.** Legacy's statements are true of its baselines.
  None of them is the Crime Scene baseline. Where a Legacy statement and a
  Crime Scene statement differ, the pages keep both and give the dates.
- **Nothing was run** against core for these pages.
- **Identifiers collide.** Legacy uses "R1" to "R5" for release rulings and
  also for the residuals of one pull request; "D1" to "D3" for defects and
  also for discrepancy lists; "C1" to "C11" for two different lists; "L1" to
  "L28" for rows of a table as well as for a report. The Crime Scene files
  use "R1" to "R11" and "R2-1" to "R2-5" for review rows. These pages say
  which is meant each time.
- **No Excavation report** was among the files. That investigation is still
  unavailable to this dossier.
