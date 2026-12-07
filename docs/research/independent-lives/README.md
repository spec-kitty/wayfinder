---
okf_version: "0.2"
title: Operation Independent Lives
description: Research in progress on the lifetimes of undertakings, execution environments, contributions, evidence and dependencies, and what Core's execution-layer incidents show.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Hub
tags: [research, independent-lives, research-evidence]
related:
  - research
---

> [!WARNING]
> **Research evidence, in progress. Not guidance and not architecture.** The
> work-package reports below are being gathered; the synthesis is not written
> yet.

# Operation Independent Lives

Research commissioned by the Architect on 7 December 2026
([commission](https://github.com/spec-kitty/wayfinder/blob/main/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md),
sections 3 to 9). It asks whether the operational difficulties seen in the
existing execution layer reveal missing or conflated responsibilities,
inadequate collaboration contracts, implementation defects, or combinations
of these.

## Reports

| Report | Work package |
|---|---|
| [WP1a: Cancelled lanes, dependants and cleanup](./wp1a-incidents-7931-7881.md) | Operational evidence, incidents #7931 and #7881 |
| [WP2: Independent lifetimes and the relationships between them](./wp2-semantic-distinctions.md) | Domain-independent semantic investigation |
| [WP4: Cross-domain scenarios and counterexamples](./wp4-scenarios-and-counterexamples.md) | Scenarios, written independently of WP2 |
| [WP6: Existing realisations in Core](./wp6-existing-realisations.md) | Evolutionary realisation reconnaissance |
| [Common brief for researchers](./researcher-common-brief.md) | The brief every researcher followed |

## Evidence limitations

- **Baseline.** Core was read at `831a32710f591b9620091d799cbade1046bcab43`
  (`main`, 2026-12-05). Its history in the research checkout is shallow.
  Statements about behaviour are true of that commit unless a report says
  otherwise.
- **Read, mostly not run.** Researchers read code, tests, records and public
  issue pages. Where something was run, the report says what.
- **A historical defect is not a current defect.** Each report says at which
  commit a defect was observed and whether it was verified at the baseline.
- **Unpublished sources.** The reports of a separate release-assurance
  investigation of Core are not public and were not read by these
  researchers. Where the synthesis uses findings relayed from that
  investigation, it will say so, and a reader cannot check them.
- **Independent researchers.** The reports were written separately and may
  disagree. Disagreements are evidence and are kept.
