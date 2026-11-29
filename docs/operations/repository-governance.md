---
title: Repository governance
description: The main branch ruleset, the CODEOWNERS entry for the Architect role, the docs validation workflow, and how labels are applied and retired.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Operations
kind: Reference
tags: [ruleset, codeowners, ci, labels]
related:
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: Repository mechanics carry the approval act; they never replace it.
  - plans/open-decisions
---

# Repository governance

> [!NOTE]
> **Perspective: observed configuration and proposals.** The ruleset section
> records the configuration as exported by the operator on 2026-11-29. The other
> sections describe files in this repository. No setting here confers
> architectural authority: a merge, a review, a label or a green check is never
> the approval act ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

## Branch ruleset

The ruleset `main_protected` (id 28340144) is active on the default branch. It
was applied by the operator; the values below are from its exported JSON.

| Setting | Value |
|---|---|
| Target | Branch, `~DEFAULT_BRANCH`; nothing excluded |
| Enforcement | `active` |
| Deletion | Blocked |
| Force push (`non_fast_forward`) | Blocked |
| Pull request required | Yes |
| Required approving reviews | 1 |
| Dismiss stale reviews on push | No |
| Require code-owner review | No |
| Require approval of the last push | No |
| Require review threads resolved | Yes |
| Extra approval for unattributed changes | Yes |
| Allowed merge methods | Merge, rebase (no squash) |
| Required status checks | None |
| Bypass | User 25401297 (`@stijn-dejongh`), mode `pull_request`: may bypass only through a pull request |

Compared with the [inception dossier](../context/inception-dossier.md#11-founding-documentation-and-publication):
the dossier named the ruleset `wayfinder-main-guard` and suggested the same
protections, one approval if feasible and a pull-request-only bypass for the sole
maintainer. The applied ruleset matches that, under the name `main_protected`.

**Planned:** the operator will add `docs-validate` (below) as a required status
check when the inception pull request merges (decided 2026-11-29). It passed on
its first run. Until then the table above is the configuration as exported; update
it once the check is added.

## CODEOWNERS

[`.github/CODEOWNERS`](../../.github/CODEOWNERS) lists `@stijn-dejongh` for the
whole repository. Under the accepted
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md), that
entry names the holder of the **Architect** role. Because the ruleset does not
require code-owner review, the file requests the Architect's review on each pull
request but blocks nothing.

## Continuous validation

[`.github/workflows/docs-validate.yml`](../../.github/workflows/docs-validate.yml)
runs on every pull request and on pushes to `main`. It installs
`@spec-kitty/doc-toolkit` from GitHub Packages, at the version pinned in the
workflow, and runs:

| Check | Script |
|---|---|
| Frontmatter against the Doc Kitty convention | `validate-frontmatter.mjs docs` |
| Internal links resolve | `check-links.mjs docs` |
| ADR index matches the ADR files | `generate-adr-index.mjs --check` |
| ADR numbers are unique | `generate-adr-index.mjs --check-ids` |

It builds no site and publishes nothing; Wayfinder has no build or runtime
dependency. Reading the package uses the workflow's own token, so the package's
settings on GitHub must grant this repository read access.

After adding or changing an ADR, regenerate the index with
`generate-adr-index.mjs --dir docs/adr --readme docs/adr/README.md` and commit it.

## Labels

The label families, their colours and the retired defaults are in
[`.github/labels.yml`](../../.github/labels.yml). Colours follow the inception
dossier:

| Family | Colour |
|---|---|
| `type:` | purple `#7057FF` |
| `area:` | blue `#1D76DB` |
| `needs:` clarification, evidence, dialectic | yellow `#FBCA04` |
| `needs:` decision, reconciliation | orange `#D93F0B` |
| `impact:` local / cross-boundary / systemic | green `#C2E0C6` / cream `#FEF2C0` / pink `#F9D0C4` |
| `blocked` | red `#B60205` |
| `deferred` | grey `#CFD3D7` |

[`scripts/apply-labels.sh`](../../scripts/apply-labels.sh) applies the manifest
with the GitHub CLI:

```sh
scripts/apply-labels.sh                  # dry run
scripts/apply-labels.sh --apply          # create or update the 25 labels
scripts/apply-labels.sh --apply --prune  # also delete GitHub's nine default labels, if unused
```

It is idempotent. It renames nothing, and `--prune` keeps any retired label that
an issue or pull request still carries. The issue forms attach their `type:`
label only once the labels exist.

## Issue forms

Six forms under [`.github/ISSUE_TEMPLATE/`](../../.github/ISSUE_TEMPLATE/), one per
`type:` label; blank issues stay enabled. What an issue is, and is not, is set out
in [CONTRIBUTING.md](../../CONTRIBUTING.md).
