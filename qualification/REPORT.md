# Navigation qualification report

Branch `site/grouped-navigation`, five commits on `origin/main` at `16bd52e`.
Nothing was pushed. This directory is not tracked.

This report covers the nine steps of section 6 of the commission
(`docs/context/architect-direction-2026-12-07-navigation.md`). It separates
what the build and the checks prove from what was only observed in a
walkthrough. No reader other than the session that made the change has used
the new navigation.

## How the site was built, and what that leaves unverified

- `site/package.json` pins `@spec-kitty/doc-toolkit` 0.7.1 from GitHub
  Packages. This machine has no registry token, so the toolkit was installed
  from the local checkout `/home/user/spec-kitty/doc-kitty/src`
  (`src/package.json` says 0.7.1; HEAD `1acc49f`, working tree clean apart from
  an untracked `package-lock.json`; the checkout has no tags, so no tag
  confirms that this commit is the published 0.7.1).
- Method: `npm pack` in that folder; a copy of `site/package.json` and
  `site/package-lock.json` in a scratch folder, with only the toolkit's entry
  pointed at the tarball; `npm ci --ignore-scripts --no-audit --no-fund`
  (635 packages). Every other dependency is therefore the version the
  committed lockfile records. Nothing of this is committed: `site/package.json`
  changes only by the new `check:navigation` script, and
  `site/package-lock.json` is untouched.
- **Not verified:** that the local toolkit equals the published 0.7.1. The
  tarball's sha512 differs from the lockfile's integrity value. That alone
  proves nothing either way, since two packings of the same files can differ,
  but it means equality is unproven. The first run of `docs-build` in CI is
  the real test.
- Build configuration, as `.github/workflows/docs-site.yml` sets it:
  `DK_PUBLISH_DRAFTS=on DK_DIAGRAM_BUILD_RENDER=client npm run build`, with
  the config's defaults for site (`https://spec-kitty.github.io`) and base
  (`/wayfinder`). Node v22.23.5 here; CI uses 22.22.
- BEFORE: `git archive 16bd52e` into a scratch folder: 96 pages built (95 and
  the 404 page). AFTER: a copy of this branch's tree: 98 pages built (97 and
  the 404 page). The two new pages are the source record and the changelog
  entry.
- The built site was served from `dist` under `/wayfinder` by a small static
  server (`serve.js`) and driven with Playwright's Chromium (`qualify.js`).
  GitHub Pages itself was not used.
- Also not verified: the workflow file change has not run in GitHub Actions;
  browsers other than Chromium; the dark theme; real phones (one emulated
  phone, iPhone 13); assistive technology.

## Step 1. Build with the deployment-equivalent configuration

```
14:49:58 [build] 98 page(s) built in 4.73s
14:49:58 [build] Complete!
```

Drafts were published: all 97 pages were built, and 87 of them are drafts. The same build with
`DK_PUBLISH_DRAFTS=off` fails, before and after this change: before, on a
dangling `related` reference to a withheld draft; after, on the first sidebar
slug of a withheld draft. The site has only ever built with drafts published.

## Step 2. Base path and directory prefix

```
sidebar links: 95 (94 internal, 1 external: https://github.com/spec-kitty/wayfinder/tree/main/docs/research/)
internal hrefs not starting with /wayfinder/: 0
HTTP status of the 94 internal hrefs: {"200":94}
request outside the base (/context/vision/): 404
generated groups as rendered: {
 "Audiences": [
  "Audiences -> /wayfinder/context/audience/",
  "The Architect (reader) -> /wayfinder/context/audience/architect/",
  "The Innocent Bystander -> /wayfinder/context/audience/innocent-bystander/",
  "The Kitty Maintainer -> /wayfinder/context/audience/kitty-maintainer/",
  "The Software Engineer -> /wayfinder/context/audience/software-engineer/"
 ],
 "Operations": [
  "Operations -> /wayfinder/operations/",
  "Repository governance -> /wayfinder/operations/repository-governance/",
  "Ways of working -> /wayfinder/operations/ways-of-working/"
 ]
}
```

The two generated groups (`folder(...)` in the navigation module) use the
directory `../docs/<folder>`, the same prefix as `docsDir` (Doc Kitty
ADR-0029). Both came out with the right pages, one of them nested inside a
hand-written group.

## Step 3. The rendered sidebar, desktop and mobile

```
## STEP 3 and screenshots
  screenshots/01-home-before.png: / (1400x1000 @2x); visible sidebar lines 7; open: (none)
  screenshots/02-context-opened-before.png: /context/ (1400x1000 @2x); visible sidebar lines 39; open: Context
  screenshots/03-context-direction-record-before.png: /context/architect-direction-2026-12-01-coherence/ (1400x1000 @2x); visible sidebar lines 39; open: Context
  screenshots/04-architecture-opened-before.png: /architecture/ (1400x1000 @2x); visible sidebar lines 20; open: Architecture
  screenshots/05-architecture-assurance-page-before.png: /architecture/invariants/ (1400x1000 @2x); visible sidebar lines 20; open: Architecture
  screenshots/06-plans-opened-before.png: /plans/ (1400x1000 @2x); visible sidebar lines 20; open: Plans
  screenshots/07-changelog-opened-before.png: /changelog/ (1400x1000 @2x); visible sidebar lines 14; open: Changelog
  screenshots/08-mobile-page-before.png: /context/vision/ (iPhone 13); visible sidebar lines 0; open: Context
  screenshots/09-mobile-menu-before.png: /context/vision/ (iPhone 13, menu open); visible sidebar lines 39; open: Context
  screenshots/10-mobile-menu-architecture-before.png: /architecture/invariants/ (iPhone 13, menu open); visible sidebar lines 20; open: Architecture
  screenshots/01-home-after.png: / (1400x1000 @2x); visible sidebar lines 7; open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
  screenshots/02-context-opened-after.png: /context/ (1400x1000 @2x); visible sidebar lines 13; open: Context | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
  screenshots/03-context-direction-record-after.png: /context/architect-direction-2026-12-01-coherence/ (1400x1000 @2x); visible sidebar lines 36; open: Context | Context > Source records | Context > Source records > Architect's direction | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
  screenshots/04-architecture-opened-after.png: /architecture/ (1400x1000 @2x); visible sidebar lines 13; open: Architecture | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
  screenshots/05-architecture-assurance-page-after.png: /architecture/invariants/ (1400x1000 @2x); visible sidebar lines 17; open: Architecture | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Architecture > Assurance | Plans > Direction and order of work
  screenshots/06-plans-opened-after.png: /plans/ (1400x1000 @2x); visible sidebar lines 17; open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans | Plans > Direction and order of work
  screenshots/07-changelog-opened-after.png: /changelog/ (1400x1000 @2x); visible sidebar lines 15; open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work | Changelog
  screenshots/08-mobile-page-after.png: /context/vision/ (iPhone 13); visible sidebar lines 0; open: Context | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
  screenshots/09-mobile-menu-after.png: /context/vision/ (iPhone 13, menu open); visible sidebar lines 13; open: Context | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
  screenshots/10-mobile-menu-architecture-after.png: /architecture/invariants/ (iPhone 13, menu open); visible sidebar lines 17; open: Architecture | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Architecture > Assurance | Plans > Direction and order of work
  screenshots/11-home-start-here-after.png: / (1400x1000 @2x); visible sidebar lines 7; open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
  mobile (iPhone 13, 390x664): menu button {"visible":true,"label":null}; after opening: current "Vision", open: Context | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work; visible lines 13; entries overflowing the viewport width: 0
  mobile: opened Source records > Architect's direction and tapped "7 Dec · Site navigation" -> /wayfinder/context/architect-direction-2026-12-07-navigation/
  before: with every group opened, 48 of 103 sidebar labels wrap onto more than one line
  after: with every group opened, 40 of 117 sidebar labels wrap onto more than one line: ["Rulings on the inception review","Strategic domain proposal","Strategic domain design brief","Charter composition proposal","Charter composition follow-up brief","5 Dec · Markers and personas","5 Dec · Ways of working ratified","5 Dec · Charter undertaking","4 Dec · Charter discussion answers","1 Dec · ADR-0 …
```

Observations:

- Context opened shows 6 lines where it showed 31 (39 lines in the whole
  sidebar became 13). The sidebar on a Context page was 1,805 px tall in a
  936 px pane; it now fits, except on a direction record, where the open list
  of 19 records makes it 1,372 px.
- **Labels still wrap.** With every group opened, 40 of 117 labels take two
  lines (48 of 103 before). The short labels were sized for the top level;
  at the third level of nesting the sidebar is narrower, and 13 of the 19
  direction labels wrap. They read, but the list is longer than intended.
- On the emulated phone the menu opens, nothing overflows the width, the
  current group is open, and a record three groups deep can be reached and
  opened.

## Step 4. Groups open for the current page

`check-navigation` verifies this for all 97 pages from the built HTML: each
page marks exactly one entry as current, its own, and every group above that
entry is open. In the browser, 16 pages in fresh sessions:

```
/
    current: null
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Context, Design handbook, Architecture, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 7; sidebar content height 936px
/context/vision/
    current: Vision
    open: Context | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Design handbook, Architecture, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 13; sidebar content height 936px
/context/audience/software-engineer/
    current: The Software Engineer
    open: Context | Context > Audiences | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Design handbook, Architecture, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 18; sidebar content height 936px
/context/architect-direction-2026-12-01-coherence/
    current: 1 Dec · Coherence
    open: Context | Context > Source records | Context > Source records > Architect's direction | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Design handbook, Architecture, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 36; sidebar content height 1372px
/context/inception-dossier/
    current: Inception dossier
    open: Context | Context > Source records | Context > Source records > Founding sources | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Design handbook, Architecture, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 20; sidebar content height 936px
/handbook/distinctions/
    current: Distinctions to preserve
    open: Design handbook | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Context, Architecture, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 12; sidebar content height 936px
/architecture/domain-language/
    current: Domain language
    open: Architecture | Architecture > Problem space: domain decomposition | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Context, Design handbook, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 16; sidebar content height 936px
/architecture/contexts/mission-coordination/
    current: Mission Coordination
    open: Architecture | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Architecture > Semantic boundaries: bounded contexts | Plans > Direction and order of work
    closed top-level: Context, Design handbook, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 15; sidebar content height 936px
/architecture/invariants/
    current: Invariants (INV)
    open: Architecture | Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Architecture > Assurance | Plans > Direction and order of work
    closed top-level: Context, Design handbook, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 17; sidebar content height 936px
/adr/0003-wayfinder-scope-authority-and-views/
    current: ADR-0003 Scope, authority and views
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Decision Records | Plans > Direction and order of work
    closed top-level: Context, Design handbook, Architecture, Plans, Operations, Changelog
    visible sidebar lines: 12; sidebar content height 936px
/plans/roadmap/
    current: Roadmap
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans | Plans > Direction and order of work
    closed top-level: Context, Design handbook, Architecture, Decision Records, Operations, Changelog
    visible sidebar lines: 17; sidebar content height 936px
/plans/charter-composition/scenarios/
    current: Scenarios
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans | Plans > Direction and order of work | Plans > Charter composition
    closed top-level: Context, Design handbook, Architecture, Decision Records, Operations, Changelog
    visible sidebar lines: 27; sidebar content height 936px
/plans/elaboration-inputs/
    current: Elaboration inputs
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans | Plans > Direction and order of work | Plans > Records of how these pages were made
    closed top-level: Context, Design handbook, Architecture, Decision Records, Operations, Changelog
    visible sidebar lines: 19; sidebar content height 936px
/operations/ways-of-working/
    current: Ways of working
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work | Operations
    closed top-level: Context, Design handbook, Architecture, Decision Records, Plans, Changelog
    visible sidebar lines: 10; sidebar content height 936px
/changelog/2026-12-07-site-navigation/
    current: 2026-12-07 Site navigation
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work | Changelog
    closed top-level: Context, Design handbook, Architecture, Decision Records, Plans, Operations
    visible sidebar lines: 15; sidebar content height 936px
/adr/template/
    current: null
    open: Architecture > Problem space: domain decomposition > Decomposition of 29 Nov | Plans > Direction and order of work
    closed top-level: Context, Design handbook, Architecture, Decision Records, Plans, Operations, Changelog
    visible sidebar lines: 7; sidebar content height 936px
```

Two nested groups are set to start open inside their parent ("Direction and
order of work" in Plans, "Decomposition of 29 Nov" in Problem space). They
appear in every "open" list above for that reason; their parents are closed
unless the current page is inside. The three excluded pages (home and the two
templates) show all seven sections closed and no current entry.

## Step 5. Previous and next

```
walked "next" from /wayfinder/context/: 94 pages, ends at /wayfinder/changelog/2026-11-29-architectural-inception/
sidebar internal links in order: 94; next-chain equals sidebar order: true
every "previous" is the page before it in the chain: true; first page has previous: null; last page has next: null
  boundary Context pages -> Audiences group:
     /wayfinder/context/principles/  (shown as prev "Vision" / next "Glossary")
     /wayfinder/context/glossary/  (shown as prev "Principles" / next "Audiences")
     /wayfinder/context/audience/  (shown as prev "Glossary" / next "The Architect (reader)")
     /wayfinder/context/audience/architect/  (shown as prev "Audiences" / next "The Innocent Bystander")
  boundary Audiences -> Source records:
     /wayfinder/context/audience/kitty-maintainer/  (shown as prev "The Innocent Bystander" / next "The Software Engineer")
     /wayfinder/context/audience/software-engineer/  (shown as prev "The Kitty Maintainer" / next "About the source records")
     /wayfinder/context/founding-sources/  (shown as prev "The Software Engineer" / next "Inception dossier")
     /wayfinder/context/inception-dossier/  (shown as prev "About the source records" / next "Inception brief")
  boundary Founding sources -> Proposals and briefs:
     /wayfinder/context/inception-brief/  (shown as prev "Inception dossier" / next "Rulings on the inception review")
     /wayfinder/context/architect-rulings-2026-11-29/  (shown as prev "Inception brief" / next "Strategic domain proposal")
     /wayfinder/context/strategic-domain-proposal/  (shown as prev "Rulings on the inception review" / next "Strategic domain design brief")
     /wayfinder/context/strategic-domain-design-brief/  (shown as prev "Strategic domain proposal" / next "Charter composition proposal")
  boundary Context -> Design handbook (section boundary):
     /wayfinder/context/architect-response-2026-11-29-closeout/  (shown as prev "1 Dec · Design handbook brief" / next "29 Nov · Strategic design response")
     /wayfinder/context/architect-response-2026-11-29-strategic-design/  (shown as prev "29 Nov · Closeout of preparation" / next "Design handbook")
     /wayfinder/handbook/  (shown as prev "29 Nov · Strategic design response" / next "Design from the problem")
     /wayfinder/handbook/design-from-the-problem/  (shown as prev "Design handbook" / next "Reasoning and evidence")
  boundary Problem space -> Semantic boundaries:
     /wayfinder/architecture/domain-decomposition/  (shown as prev "Architecture" / next "Domain language")
     /wayfinder/architecture/domain-language/  (shown as prev "Strategic domain decomposition" / next "Semantic boundaries: bounded contexts")
     /wayfinder/architecture/contexts/  (shown as prev "Domain language" / next "Mission Coordination")
     /wayfinder/architecture/contexts/mission-coordination/  (shown as prev "Semantic boundaries: bounded contexts" / next "Logical architecture")
  boundary Architecture (external link skipped) -> Decision Records:
     /wayfinder/architecture/assurance/  (shown as prev "Acceptance scenarios (AS)" / next "Implementation evidence")
     /wayfinder/architecture/observed-implementation/  (shown as prev "Assurance and human governance" / next "Decision Records")
     /wayfinder/adr/  (shown as prev "Implementation evidence" / next "ADR-0001 Authority and lifecycle")
     /wayfinder/adr/0001-architectural-authority-and-knowledge-lifecycle/  (shown as prev "Decision Records" / next "ADR-0002 Founding logical architecture")
  boundary Plans -> Operations:
     /wayfinder/plans/strategic-design-validation/  (shown as prev "Questions and approaches (CQ)" / next "Elaboration inputs")
     /wayfinder/plans/elaboration-inputs/  (shown as prev "Strategic design validation" / next "Operations")
     /wayfinder/operations/  (shown as prev "Elaboration inputs" / next "Repository governance")
     /wayfinder/operations/repository-governance/  (shown as prev "Operations" / next "Ways of working")
  excluded page /: prev=null next=null
  excluded page /adr/template/: prev=null next=null
  excluded page /architecture/contexts/template/: prev=null next=null
  BEFORE /adr/template/: prev=/wayfinder/adr/0004-core-adapts-to-the-intended-charter-and-events-contracts/ next=/wayfinder/plans/
  BEFORE /: next=null
```

The full sequence is in `prev-next-sequence.txt`.

- **A defect found and fixed here.** Starlight builds previous and next from
  the sidebar, external links included. The first build sent "next" from
  Implementation evidence to GitHub, and the chain stopped there. The
  navigation module now exports a small route middleware that steps over an
  external link, and the check fails if any previous or next link leaves the
  site.
- **A second difference, also corrected.** The generated sidebar showed a
  hub's title in previous and next ("Design handbook") although the sidebar
  said "Overview". The hand-written sidebar showed "Overview". The middleware
  shows the name of the hub's group instead.
- **A difference that remains.** Previous and next now show the short sidebar
  labels ("29 Nov · Strategic design response"), not full page titles.
- The templates had previous and next links before, because they were in the
  sidebar. They have none now, like the home page.

## Step 6. Existing URLs and deep links

```
page URLs in BEFORE: 95; resolve 200 in AFTER: 95; failing: none
pages in AFTER: 97; new: changelog/2026-12-07-site-navigation/, context/architect-direction-2026-12-07-navigation/; removed: none
anchors (id attributes inside <main>) in BEFORE: 1038; missing in AFTER: none
sitemap URLs in BEFORE: 9; absent from AFTER sitemap: 0
  /plans/open-decisions/#d-05-allocation-and-verification-bindings -> HTTP 200, target <H3> "D-05 Allocation and verification bindings" at 88px from the top of the viewport
  /plans/open-decisions/#questions-for-the-operator -> HTTP 200, target <H2> "Questions for the operator" at 88px from the top of the viewport
  /architecture/assurance/#the-traceability-chain -> HTTP 200, target <H2> "The traceability chain" at 88px from the top of the viewport
  /context/founding-sources/#founding-source-records -> HTTP 200, target <H2> "Founding source records" at 88px from the top of the viewport
  /architecture/#assurance -> HTTP 200, target <H2> "Assurance" at 88px from the top of the viewport
  /plans/#open-questions -> HTTP 200, target <H2> "Open questions" at 88px from the top of the viewport
  /context/#source-records -> HTTP 200, target <H2> "Source records" at 88px from the top of the viewport
  /#status -> HTTP 200, target <H2> "Status" at 88px from the top of the viewport
  /#four-different-things -> HTTP 200, target <H2> "Four different things" at 88px from the top of the viewport
  /context/inception-dossier/#10-two-independent-development-tracks -> HTTP 200, target <H2> "10 Two independent development tracks" at 88px from the top of the viewport
```

Every one of the 95 addresses of the BEFORE build answers 200 in the AFTER
build, and every one of the 1,038 anchors inside the pages' content still
exists. Hub headings were kept as they were for this reason (see
deviations). The sitemap lists only pages that are not drafts, hence 9.

## Step 7. The existing checks and the coverage check

`npm run validate` (`validate.txt`):

```
index names: README (from astro.config.mjs)
excluded folders: research (from astro.config.mjs)
⚠ ../docs/architecture/contexts/template.md: `type: Template` but path suggests `Architecture`
✓ 97 file(s) valid against DocKitty across 1 root(s): ../docs (1 warning(s)).
check-links: DK_PUBLISH_DRAFTS=on (from: default; site root: .; mode: production)
✓ 1783 internal reference(s) resolve across 127 file(s) in 1 root(s): ../docs.
```

`npm run check:built-links` (`check-built-links.txt`):

```
assert-no-broken-links: OK — every internal <a href> in dist resolves (base "/wayfinder"), and every RSS/llms.txt/agent-API absolute URL carries it (site "https://spec-kitty.github.io").
```

ADR index: `✓ ../docs/adr/README.md is regeneration-clean (ADR index in sync).` and `✓ 4 ADR id(s), all unique`.

`npm run check:navigation` (`check-navigation.txt`), after its self-test:

```
check-navigation --self-test: OK, 23 case(s).
check-navigation: 97 published page(s) in dist; 94 in the sidebar; 3 deliberately excluded; 1 external link(s).
  top-level groups: Context, Design handbook, Architecture, Decision Records, Plans, Operations, Changelog
  note: Section "Research evidence" (research) is in the registry and is excluded from the site, so it has no group.
  excluded: (the site root) (The home page. The site title links to it from every page.)
  excluded: adr/template (A template, not a decision record. Linked from the Decision Records hub.)
  excluded: architecture/contexts/template (A template, not a canvas. Linked from the Bounded contexts hub.)
  external, not a page: "Research evidence (external, on GitHub)" in Architecture > Evidence -> https://github.com/spec-kitty/wayfinder/tree/main/docs/research/
  generated from context/audience/: Context > Audiences -> context/audience, context/audience/architect, context/audience/innocent-bystander, context/audience/kitty-maintainer, context/audience/software-engineer
  generated from operations/: Operations -> operations, operations/repository-governance, operations/ways-of-working
check-navigation: OK. Every published page is in the sidebar once or is deliberately excluded; every entry resolves; the top-level groups match docs/_meta/sections.yaml.
```

## Step 8. Discovery journeys of the four personas

**This is a scripted walkthrough by the session that built the navigation. It
is not a test with readers, and it does not show that the navigation is
usable.** It shows that each path exists and how many clicks it takes.

```
  Bystander, via Start here: Vision: 1 click(s): / -> /context/vision/
  Bystander, via Start here: Vision, then Glossary from the sidebar: 2 click(s): / -> /context/vision/ -> /context/glossary/
  Bystander, sidebar only: Context > Vision: 2 click(s): / -> [open "Context"] -> /context/vision/
  Bystander, on to the architecture overview: 1 click(s): / -> /architecture/
  Engineer, via Start here: Logical architecture: 1 click(s): / -> /architecture/logical-architecture/
  Engineer, via Start here: invariants: 1 click(s): / -> /architecture/invariants/
  Engineer, sidebar only: Architecture > Solution space > Logical architecture: 3 click(s): / -> [open "Architecture"] -> [open "Solution space"] -> /architecture/logical-architecture/
  Engineer, from Logical architecture to the invariants by sidebar: 3 click(s): / -> /architecture/logical-architecture/ -> [open "Assurance"] -> /architecture/invariants/
  Engineer, a decision: Decision Records > ADR-0004: 2 click(s): / -> [open "Decision Records"] -> /adr/0004-core-adapts-to-the-intended-charter-and-events-contracts/
  Architect (reader), via Start here: open decisions: 1 click(s): / -> /plans/open-decisions/
  Architect (reader), via Start here: source records, then the newest direction: 3 click(s): / -> /context/founding-sources/ -> [open "Architect's direction"] -> /context/architect-direction-2026-12-07-navigation/
  Architect (reader), sidebar only: newest direction record: 4 click(s): / -> [open "Context"] -> [open "Source records"] -> [open "Architect's direction"] -> /context/architect-direction-2026-12-07-navigation/
  Architect (reader), sidebar only: rulings C-01 to C-25: 3 click(s): / -> [open "Plans"] -> [open "Open questions"] -> /plans/strategic-design-conflicts/
  Maintainer, via Start here: Plans, then Roadmap: 2 click(s): / -> /plans/ -> /plans/roadmap/
  Maintainer, via Start here: Changelog, then the newest entry: 2 click(s): / -> /changelog/ -> /changelog/2026-12-07-site-navigation/
  Maintainer, sidebar only: the Charter overview: 3 click(s): / -> [open "Architecture"] -> [open "Solution space"] -> /architecture/charter/
  Any reader: the research evidence link: 2 click(s): / -> [open "Architecture"] -> [open "Evidence"]
  Any reader: back to the home page from a deep page: 2 click(s): / -> /plans/open-decisions/ -> /
  BEFORE, Context opened: 31 lines; Vision is line 31, Principles line 28, Glossary line 25
  AFTER, Context opened: 6 lines: Overview | Vision | Principles | Glossary | Audiences | Source records
```

Where a reader would probably hesitate:

1. **"Start here, by reader" is the third thing on the home page**, after the
   introduction and Status, about one screen down at 1400 × 1000. A newcomer
   who does not scroll meets seven closed sections first. It is in "On this
   page" on the right.
2. **Innocent Bystander.** One click to Vision. The third suggestion, the
   Architecture overview, is a candidate architecture in three views; it may
   be more than a newcomer wants. The domain architecture's structural view,
   which the proposal suggested, is not on this baseline.
3. **Software Engineer.** One click to each start. From the sidebar alone,
   "Logical architecture" is behind "Solution space: logical architecture":
   the reader must know or guess which view holds component
   responsibilities. The three long group names each take two lines.
4. **Architect (reader).** The newest direction is four clicks from the home
   page by sidebar (Context, Source records, Architect's direction, the
   record) and two by the Context hub, whose table is newest first. A reader
   who wants "the latest ruling" may not look under "Source records" first.
   Two labels differ only by a hyphen in their ranges ("C1 to C8", "C-01 to
   C-25"); the Plans hub explains the difference, the sidebar cannot.
5. **Kitty Maintainer.** Two clicks to Roadmap or to the newest changelog
   entry. Nothing in the navigation is organised by component, so "what is
   expected of my component" still means reading Logical architecture and
   following links; this change does not alter that.
6. **Audiences and Operations** show their hub under its title ("Audiences",
   "Operations"), where every other group says "Overview" (see deviations).
7. **The external research link** is the only sidebar entry that leaves the
   site. Its label says so; it has no icon.

## Step 9. The coverage check detects faults

Each demonstration is a real build of a scratch copy with one temporary edit
to `site/src/navigation.mjs` (`demo.sh`). Full outputs are in the `demo-*`
files.

**1. An omitted page** (the Roadmap line removed):

```
<         page('Roadmap', 'plans/roadmap'),
--- build
build exit status: 0
14:50:54 [build] 98 page(s) built in 7.44s
--- npm run check:built-links

assert-no-broken-links: OK — every internal <a href> in dist resolves (base "/wayfinder"), and every RSS/llms.txt/agent-API absolute URL carries it (site "https://spec-kitty.github.io").
check:built-links exit status: 0
--- node scripts/check-navigation.mjs dist --base /wayfinder --site https://spec-kitty.github.io
check-navigation: 97 published page(s) in dist; 93 in the sidebar; 3 deliberately excluded; 1 external link(s).

check-navigation: FAILED with 1 fault(s):
  ✗ [omitted] plans/roadmap is published and is not in the sidebar. Add it to a group in site/src/navigation.mjs, or to excludedFromNavigation with a reason.
check-navigation exit status: 1
```

**2. A duplicate entry** (the Glossary listed twice):

```
>     page('Glossary again', 'context/glossary'),
--- build
build exit status: 0
14:51:03 [build] 98 page(s) built in 3.97s
--- npm run check:built-links

assert-no-broken-links: OK — every internal <a href> in dist resolves (base "/wayfinder"), and every RSS/llms.txt/agent-API absolute URL carries it (site "https://spec-kitty.github.io").
check:built-links exit status: 0
--- node scripts/check-navigation.mjs dist --base /wayfinder --site https://spec-kitty.github.io
check-navigation: 97 published page(s) in dist; 94 in the sidebar; 3 deliberately excluded; 1 external link(s).

check-navigation: FAILED with 1 fault(s):
  ✗ [duplicate] context/glossary is in the sidebar 2 times: "Glossary" in Context; "Glossary again" in Context. A page is listed once.
check-navigation exit status: 1
```

**3. An invalid internal destination**, written as a link:

```
>         { label: 'Milestones', link: '/plans/milestones/' },
--- build
build exit status: 0
14:51:13 [build] 98 page(s) built in 4.32s
--- npm run check:built-links

assert-no-broken-links: FAILED — 97 broken internal link(s) or external image(s):
  ✖ adr/0001-architectural-authority-and-knowledge-lifecycle/index.html → /wayfinder/plans/milestones/ (resolved: /wayfinder/plans/milestones/): no matching page or file in dist
  ✖ adr/0002-founding-logical-architecture/index.html → /wayfinder/plans/milestones/ (resolved: /wayfinder/plans/milestones/): no matching page or file in dist
  ✖ adr/0003-wayfinder-scope-authority-and-views/index.html → /wayfinder/plans/milestones/ (resolved: /wayfinder/plans/milestones/): no matching page or file in dist
  ✖ adr/0004-core-adapts-to-the-intended-charter-and-events-contracts/index.html → /wayfinder/plans/milestones/ (resolved: /wayfinder/plans/milestones/): no matching page or file in dist
check:built-links exit status: 1
--- node scripts/check-navigation.mjs dist --base /wayfinder --site https://spec-kitty.github.io
check-navigation: 97 published page(s) in dist; 94 in the sidebar; 3 deliberately excluded; 1 external link(s).

check-navigation: FAILED with 1 fault(s):
  ✗ [missing-destination] "Milestones" in Plans > Direction and order of work points to plans/milestones, and the built site has no such page.
check-navigation exit status: 1
```

The same fault written as a slug never reaches the check: Starlight refuses
to build (`demo-3b-invalid-destination-slug.txt`,
`The slug "plans/milestones" specified in the Starlight sidebar config does not exist`).
The module uses slugs, so the build is the first guard and the check the
second.

**The self-test** (`npm run check:navigation` runs it first, in CI too)
drives the same checks against a small made-up site, one fault at a time:

```
✓ a consistent site passes
✓ an omitted page is detected [omitted]
✓ a duplicate entry is detected [duplicate]
✓ an invalid internal destination is detected [missing-destination]
✓ an excluded page that is also listed is detected [excluded-but-listed]
✓ an exclusion for a page that no longer exists is detected [stale-exclusion]
✓ an exclusion without a reason is detected [exclusion-without-reason]
✓ an external link that points into the site is detected [external-is-a-page]
✓ an internal link without the base path is detected [base-path]
✓ top-level groups out of registry order are detected [top-level]
✓ a top-level group the registry does not have is detected [top-level]
✓ a page under another section is detected [wrong-section]
✓ a generated group that came out empty is detected [generated-group]
✓ a generated group holding a page of another folder is detected [generated-group]
✓ a generated group that lists a page twice is detected [duplicate]
✓ the parser reads nested groups
✓ the parser decodes labels
✓ the parser marks the current entry and its open groups
✓ the parser leaves closed groups closed
✓ the parser ignores navigation outside the sidebar
✓ groups generated from a folder are read from the configuration
✓ a next link that leaves the site is detected
✓ a next link that stays on the site passes
```

## The sidebar before (103 lines) and after (117 lines)

After, as rendered (`sidebar-after.txt` has the addresses). A trailing `/`
marks a group:

```text
Context/
  Overview
  Vision
  Principles
  Glossary
  Audiences/
    Audiences
    The Architect (reader)
    The Innocent Bystander
    The Kitty Maintainer
    The Software Engineer
  Source records/
    About the source records
    Founding sources/
      Inception dossier
      Inception brief
      Rulings on the inception review
    Proposals and briefs/
      Strategic domain proposal
      Strategic domain design brief
      Charter composition proposal
      Charter composition brief
      Charter composition follow-up brief
    Architect's direction/
      7 Dec · Site navigation
      5 Dec · Markers and personas
      5 Dec · Ways of working ratified
      5 Dec · Charter undertaking
      4 Dec · Charter discussion answers
      3 Dec · Charter proposal
      1 Dec · ADR-0004 accepted
      1 Dec · Wayfinder and Charter
      1 Dec · Status, naming, Charter
      1 Dec · Final wording
      1 Dec · Principle, views, authorisation
      1 Dec · Reconciliation
      1 Dec · Coherence
      1 Dec · Preparation to composition
      1 Dec · Core, Charter and Events
      1 Dec · Research placement
      1 Dec · Design handbook brief
      29 Nov · Closeout of preparation
      29 Nov · Strategic design response
Design handbook/
  Overview
  Design from the problem
  Reasoning and evidence
  Distinctions to preserve
  Design sessions
Architecture/
  Overview
  Problem space: domain decomposition/
    Decomposition of 29 Nov/
      Strategic domain decomposition
      Domain language
  Semantic boundaries: bounded contexts/
    Overview
    Mission Coordination
  Solution space: logical architecture/
    Logical architecture
    Charter
    Domain-to-responsibility mapping
    Coordination semantics
  Assurance/
    Quality attributes (QA)
    Invariants (INV)
    Acceptance scenarios (AS)
    Assurance and human governance
  Evidence/
    Implementation evidence
    Research evidence (external, on GitHub)  [external link]
Decision Records/
  Overview
  ADR-0001 Authority and lifecycle
  ADR-0002 Founding logical architecture
  ADR-0003 Scope, authority and views
  ADR-0004 Core adapts
Plans/
  Overview
  Direction and order of work/
    Strategic direction
    Roadmap
    Charter dependencies
    Composition experiment
    Architectural elaboration
  Open questions/
    Open decisions (D-01 to D-16)
    Design session companion (1 to 7)
    Discussion agenda (C1 to C8)
    Rulings and uncertainties (C-01 to C-25)
  Charter composition/
    Overview
    Reconciliation
    Terms and boundaries
    Discovery and elicitation
    Scenarios
    Candidate guarantees
    Research correlation
    What the interview showed
    Participation and authority
    Questions and approaches (CQ)
  Records of how these pages were made/
    Strategic design validation
    Elaboration inputs
Operations/
  Operations
  Repository governance
  Ways of working
Changelog/
  Overview
  2026-12-07 Site navigation
  2026-12-03 Charter proposal and composition
  2026-12-01 Strategic direction
  2026-12-01 Design handbook
  2026-11-29 Strategic domain design
  2026-11-29 Publication
  2026-11-29 Architectural inception
```

Before, as rendered (`sidebar-before.txt`):

```text
Context/
  Overview
  Architect's acceptance of ADR-0004 and commission of the article
  Architect's brief on evidence preservation and the design handbook
  Architect's confirmation of the markers and approval of the personas
  Architect's direction on ADR-0004, Wayfinder's purpose and architectural coherence
  Architect's direction on Core, Charter and Events
  Architect's strategic direction - from preparation to composition
  Architect's direction on ADR-0004 and ADR-0005 wording, public wording and research
  Architect's direction on the general principle, the three views and authorisation integrity
  Architect's direction on the architectural reconciliation
  Architect's direction on where research evidence is kept
  Architect's direction on Wayfinder and Charter
  Architect's direction on the Wayfinder charter proposal
  Architect's direction on the Charter undertaking
  Architect's answers on status, naming and the Charter direction
  Architect's answers in the Wayfinder charter discussion
  Architect's ratification of the ways of working
  Architect's closeout of the preparatory phase
  Architect's response on the strategic design
  Architect's rulings on the inception review
  Preference-driven Charter composition brief
  Charter composition and independent utility brief
  Preference-driven Charter composition proposal
  Source records
  Glossary
  Architectural inception brief
  Architectural inception dossier
  Principles
  Strategic domain design brief
  Strategic domain decomposition proposal
  Vision
  Audiences/
    Overview
    The Architect (reader)
    The Innocent Bystander
    The Kitty Maintainer
    The Software Engineer
Design handbook/
  Overview
  Design from the problem
  Reasoning and evidence
  Distinctions to preserve
  Design sessions
Architecture/
  Overview
  Strategic domain decomposition
  Domain language
  Logical architecture
  Charter
  Domain-to-responsibility mapping
  Coordination semantics
  Quality attributes
  Architectural invariants
  Acceptance scenarios
  Historical implementation evidence
  Architectural assurance and effective human governance
  Bounded contexts/
    Overview
    Mission Coordination (candidate canvas)
Decision Records/
  Overview
  ADR-0001: Architectural authority and the knowledge lifecycle
  ADR-0002: Founding logical architecture
  ADR-0003: Wayfinder's scope, authority and architectural views
  ADR-0004: Core adapts to the intended Charter and Events contracts
  ADR-NNNN: Title
Plans/
  Overview
  Strategic direction
  Architectural elaboration
  Roadmap
  Dependencies for Charter stability and initial integration
  Open decisions
  Composition experiment
  Design session companion
  Discussion agenda
  Strategic design rulings and remaining uncertainties
  Elaboration inputs
  Strategic design validation
  Preference-driven Charter composition/
    Overview
    Candidate guarantees for Charter composition
    Preference-driven discovery and elicitation
    What the charter interview showed
    Participation and delegated authority
    Charter composition - questions and alternative approaches
    Reconciliation with the intended Charter model
    Charter composition and the existing research
    Charter composition scenarios
    Terms and semantic boundaries for Charter composition
Operations/
  Overview
  Repository governance
  Ways of working
Changelog/
  Overview
  Architectural inception
  Publication, founding sources and the elaboration model
  Strategic domain design
  Design handbook and discussion agenda
  Strategic direction and roadmap
  Charter proposal trial and Charter composition material
```

Entry counts after: Context 36 pages (4 orientation, Audiences 5, Source
records 27: 1 index, 3 founding, 5 proposals and briefs, 19 directions);
Design handbook 5; Architecture 14 pages and 1 external link (Overview 1,
Problem space 2, Semantic boundaries 2, Solution space 4, Assurance 4,
Evidence 1 and the link); Decision Records 5; Plans 22 (Overview 1, Direction
5, Open questions 4, Charter composition 10, Records 2); Operations 3;
Changelog 8. Total 94 pages (the one external link is not a page). Not in the
sidebar: the home page and the two templates.

## Deviations from the proposal, and why

1. **Baseline.** The proposal's tree was for the working branch (118 pages).
   This is `origin/main` (97 pages with the two new ones). The 18 domain
   pages, 4 records and 1 changelog entry of Operation Cartography are not
   listed, as section 7 of the commission requires.
2. **File name.** `site/src/navigation.mjs`, not `site/sidebar.mjs`: it also
   holds the exclusion list and the previous/next correction, so that
   everything about navigation is in one module.
3. **Order of the direction records and changelog**: newest first, as the
   commission's answer 4 says. The proposal already had this.
4. **Only two groups are generated from a folder: Audiences and Operations.**
   Starlight's generated group puts the folder's index among the pages by
   `sidebar.order` and then by file name, labels each page by its title, and
   lists everything in the folder. So:
   - Design handbook and Bounded contexts: their pages carry `sidebar.order`,
     which puts the hub last. Listed by hand.
   - Charter composition: no order in the files; a generated group would be
     alphabetical, not the hub's reading order. Listed by hand.
   - Decision Records: the template would be listed, and titles are long.
     Listed by hand.
   - Changelog: generated order is oldest first. Listed by hand.
   - Audiences and Operations are generated. Two consequences: the hub is
     labelled by its title, not "Overview"; and Audiences is in file-name
     order (Architect, Bystander, Maintainer, Engineer), as on the site today,
     not the proposal's order (Bystander, Engineer, Architect, Maintainer).
     Operations is Repository governance then Ways of working, as its hub has
     them; the proposal had them the other way round.
5. **Solution space order** follows the Architecture hub and the pages' own
   `sidebar.order`: Logical architecture, Charter, Domain-to-responsibility
   mapping, Coordination semantics. The proposal had the last two swapped.
6. **"Evidence" is a group**, holding Implementation evidence and the one
   external link, "Research evidence (external, on GitHub)". The proposal had
   a single link and left the research link as an open question; the
   commission's answer 6 asked for it inside an Architecture group.
7. **"Decomposition of 29 Nov" starts open** inside Problem space, because on
   this baseline it is that group's only content. The reconciliation closes
   it.
8. **Hub headings were not renamed.** The proposal suggested adding the view
   name to the Architecture hub's three view headings. That would change
   their anchors. The view name is the first line under each heading instead,
   and no anchor changes.
9. **The Context hub is split into three tables** under the sidebar's three
   headings (the proposal offered this or a "Kind" column). All 26 rows are
   kept word for word; one row is added.
10. **Start here, by reader**: three links per reader, all to pages on this
    baseline. The proposal's Bystander row pointed at domain architecture
    pages that are not here; the Maintainer row was shortened from five links
    to three, two of them hubs.
11. **The Audiences hub was not reordered** to match the generated order. Its
    table of four is in a different order from the sidebar. It was left alone
    because it records the personas' approval.
12. **The coverage check is larger than the sketch** (about 30 lines were
    proposed). The commission asked for the effective sidebar, generated
    groups, exclusions, externals and the registry; it reads the built HTML
    and carries its own self-test.
13. **Previous/next correction** (step 5) was not in the proposal. It was
    needed once the external link was in the sidebar.

## Integration strategy for Operation Cartography

This change does not depend on PR #8 and lists none of its pages.

- **Whichever lands second fails `docs-build` until reconciled.** The check
  reports every published page that is not in the sidebar. Simulated here with
  23 stub pages at the paths the Cartography branch adds (stubs, not copies):
  23 `[omitted]` faults (`demo-4-…`).
- **The reconciliation is written into the module.** Every line to add is
  already in `site/src/navigation.mjs`, marked `// [cartography] `: the domain
  architecture block at the top of "Problem space: domain decomposition"
  (hub, Reconciliation, Questions, then "The domains" with 8 pages and
  "Across the domains" with 7), the four records of 7 December under
  "Architect's direction", and the changelog entry. Steps, as the comment in
  the module gives them:
  1. `sed -i 's|// \[cartography\] ||' site/src/navigation.mjs`
  2. delete `{ collapsed: false }` from 'Decomposition of 29 Nov';
  3. delete the comment;
  4. align the hubs; build; `npm run check:navigation`.
  Simulated with the same stubs: the check passes with 120 pages, 117 in the
  sidebar (`demo-5-…`). The 7 December domain architecture comes first and the
  29 November decomposition follows, labelled by date only.
- **Merge conflicts to expect**, all small, because both branches edit the
  same hubs: `docs/context/README.md` (their four rows go into the
  "Architect's direction" table, newest first), `docs/context/founding-sources.md`
  (adjacent rows and `related` lines), `docs/changelog/README.md` (adjacent
  lines), `docs/architecture/README.md` (their new bullet under Problem
  space; put it above the 29 November pages and split "Problem space" to
  match the sidebar) and `docs/plans/README.md`. The domain architecture's
  own hub (`docs/architecture/domain/README.md`) should then split its table
  into "The domains" and "Across the domains".
- **Not checked:** the labels in the marked lines against the real pages'
  content. The slugs match the branch's file list; the labels are the
  proposal's.

## What the commission asked for that is not done here

- Section 8, the capability request to the Doc Kitty maintainers, and the
  pull request itself with its reference to that request: left to the
  coordinator, as instructed.
- "Actual navigation usability" (section 6): not established. See step 8.
- Deployment equivalence is qualified by the toolkit installation described
  at the top.

## Files in this directory

- `REPORT.md`: this report.
- `qualification-log.txt`: the full output of `qualify.js`.
- `prev-next-sequence.txt`: the 94 pages in previous/next order.
- `sidebar-before.txt`, `sidebar-after.txt`: the rendered sidebars with addresses.
- `validate.txt`, `check-built-links.txt`, `check-navigation.txt`: check outputs on the final build.
- `demo-1-…` to `demo-5-…`: the failure demonstrations and the Cartography simulations.
- `qualify.js`, `serve.js`, `build-after.sh`, `demo.sh`, `stubs.py`: the scripts used. They hold scratch paths of this session.
- `screenshots/` (PNG, device scale factor 2; desktop 1400 × 1000, mobile iPhone 13 emulation), each as `-before` and `-after`:
  - `01-home`: the home page, all sections closed.
  - `02-context-opened`: the Context hub.
  - `03-context-direction-record`: a direction record, three groups deep.
  - `04-architecture-opened`: the Architecture hub.
  - `05-architecture-assurance-page`: Invariants, inside Assurance.
  - `06-plans-opened`: the Plans hub.
  - `07-changelog-opened`: the Changelog hub.
  - `08-mobile-page`: Vision on the phone.
  - `09-mobile-menu`: the same with the menu open.
  - `10-mobile-menu-architecture`: Invariants on the phone, menu open.
  - `11-home-start-here-after`: "Start here, by reader" (after only).
