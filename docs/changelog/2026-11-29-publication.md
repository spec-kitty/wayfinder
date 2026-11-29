---
title: Publication to GitHub Pages
description: The knowledge base is rendered with the Doc Kitty toolkit and published to GitHub Pages; a section registry is added and out-of-tree links become repository URLs.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Changelog
kind: Changelog
tags: [publication]
related:
  - operations/repository-governance
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# 2026-11-29 — Publication to GitHub Pages

**The knowledge base can be read as a site.** A workflow renders `docs/` and
publishes it to `https://spec-kitty.github.io/wayfinder/` on every push to
`main`. Publication approves nothing: drafts are published as drafts.

## What changed

- **Site project.** `site/` renders `../docs` with `@spec-kitty/doc-toolkit`
  0.7.1. Nothing in `docs/` depends on it.
- **Workflow.** `docs-site.yml` validates, builds and checks links on every pull
  request, and deploys from `main`
  ([publication](../operations/repository-governance.md#publication)).
- **Section registry.** `docs/_meta/sections.yaml` gives the six sections their
  labels and order, as the Doc Kitty convention expects.
- **Links.** Fifteen links from pages to files outside `docs/` are now full
  repository URLs, so they work on the site. Three of them are in ADR-0001,
  which is accepted: only the link targets changed, not its text.
