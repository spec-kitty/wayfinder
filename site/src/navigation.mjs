// @ts-check
/*
 * The site's navigation: the sidebar, written by hand.
 *
 * What this is. The grouped sidebar of the Wayfinder site, passed to the Doc
 * Kitty toolkit as its `sidebar` option by ../astro.config.mjs. It groups pages
 * for readers. It moves no file and changes no address: a group here is not a
 * folder, and a label here is presentation only. A page's title, text, status
 * and location are whatever the page itself says.
 *
 * Why it is written by hand. The toolkit's generated sidebar can only group by
 * folder. The Architect's direction of 7 December 2026
 * (docs/context/architect-direction-2026-12-07-navigation.md) accepts this
 * file as an INTERIM realisation, until the toolkit can express logical groups
 * independently of directories. It is kept in this one module so that it can
 * be replaced in one step. Removing the `sidebar` option and the
 * `routeMiddleware` line from ../astro.config.mjs returns the site to the
 * generated sidebar. That file also takes DOCS_DIR from here; keep that
 * constant, or inline it there, if this module is deleted.
 *
 * How to add a page.
 *   1. Add one `page('Short label', '<slug>')` line to the group it belongs
 *      to. The slug is the page's path under docs/ without `.md`; a folder's
 *      README.md is the folder itself (`plans/charter-composition`).
 *   2. A page in a folder listed with `folder(...)` needs no line: that group
 *      is generated from the folder. Today this is Operations only.
 *   3. Add the page to its hub (the README.md of its section), under the same
 *      heading and in the same order, so that a reader on GitHub sees the same
 *      map.
 *   4. To keep a page out of the sidebar on purpose, add it to
 *      `excludedFromNavigation` below, with the reason, and link it from a hub.
 *   5. Run `npm run build` and then `npm run check:navigation`. The check reads
 *      the sidebar of the built site and fails when a published page is
 *      missing, listed twice, or listed but absent.
 *
 * Rules the check enforces. Every published page appears exactly once, or is
 * in `excludedFromNavigation`. The top-level groups are the sections of
 * docs/_meta/sections.yaml that the site publishes, with the same labels, in
 * the same order, and each holds only pages of its own section.
 *
 * Order. Orientation pages come first. Dated direction records and changelog
 * entries are newest first. Everything else is in reading order.
 *
 * Previous and next. The links at the foot of a page follow the order of this
 * sidebar. `onRequest`, at the end of this file, keeps them on the site: they
 * step over an external link.
 */

/**
 * The folder that holds the pages, as Astro records it relative to this
 * project. It MUST equal `docsDir` in ../astro.config.mjs. A generated group
 * needs it as a prefix (Doc Kitty ADR-0029); without it the group is empty.
 */
export const DOCS_DIR = '../docs';

/** A page of this site, by slug, with the label the sidebar shows. */
const page = (label, slug) => ({ label, slug });

/** A group that exists only here. It starts closed and opens for the current page. */
const group = (label, items, { collapsed = true } = {}) => ({ label, collapsed, items });

/**
 * A group generated from a folder under docs/. Use it only where the generated
 * result is the intended one: the folder's own index first, then its pages by
 * file name. A page with `sidebar.order` sorts before the index, and each page
 * shows its own title.
 */
const folder = (label, directory, { collapsed = true } = {}) => ({
  label,
  collapsed,
  items: [{ autogenerate: { directory: `${DOCS_DIR}/${directory}` } }],
});

/** A link that leaves the site. It is not a page of the site and is labelled as external. */
const external = (label, href) => ({
  label,
  link: href,
  attrs: { rel: 'external', 'data-external': 'true' },
});

/**
 * Published pages that are deliberately not in the sidebar. This is the only
 * such list. Each entry is a slug ('' is the site root) and the reason. The
 * navigation check fails when a published page is neither in the sidebar nor
 * here, when an entry here is also in the sidebar, and when an entry here no
 * longer exists.
 */
export const excludedFromNavigation = [
  { slug: '', reason: 'The home page. The site title links to it from every page.' },
  {
    slug: 'adr/template',
    reason: 'A template, not a decision record. Linked from the Decision Records hub.',
  },
  {
    slug: 'architecture/contexts/template',
    reason: 'A template, not a canvas. Linked from the Bounded contexts hub.',
  },
];

/** The sidebar, in the form Starlight takes. */
export const sidebar = [
  group('Context', [
    page('Overview', 'context'),
    page('Vision', 'context/vision'),
    page('Principles', 'context/principles'),
    page('Glossary', 'context/glossary'),
    // Listed, not generated: the hub's reading order is not file-name order.
    group('Audiences', [
      page('Overview', 'context/audience'),
      page('The Innocent Bystander', 'context/audience/innocent-bystander'),
      page('The Software Engineer', 'context/audience/software-engineer'),
      page('The Architect (reader)', 'context/audience/architect'),
      page('The Kitty Maintainer', 'context/audience/kitty-maintainer'),
    ]),
    // The three kinds are those docs/context/founding-sources.md defines.
    group('Source records', [
      page('About the source records', 'context/founding-sources'),
      // Reading order.
      group('Founding sources', [
        page('Inception dossier', 'context/inception-dossier'),
        page('Inception brief', 'context/inception-brief'),
        page('Rulings on the inception review', 'context/architect-rulings-2026-11-29'),
      ]),
      // Reading order: each proposal, then the assignments that came with it.
      group('Proposals and briefs', [
        page('Strategic domain proposal', 'context/strategic-domain-proposal'),
        page('Strategic domain design brief', 'context/strategic-domain-design-brief'),
        page('Charter composition proposal', 'context/charter-composition-proposal'),
        page('Charter composition brief', 'context/charter-composition-brief'),
        page('Charter composition follow-up brief', 'context/charter-composition-follow-up-brief'),
      ]),
      // Newest first. A new record goes at the top. Add the year to the labels
      // once the list spans two years.
      group("Architect's direction", [
        page('7 Dec · Site navigation', 'context/architect-direction-2026-12-07-navigation'),
        // [cartography] page('7 Dec · Independent Lives material', 'context/architect-notes-2026-12-07-independent-lives-supporting-material'),
        // [cartography] page('7 Dec · Cartography response', 'context/architect-response-2026-12-07-cartography-and-independent-lives'),
        // [cartography] page('7 Dec · Cartography clarification', 'context/architect-direction-2026-12-07-cartography-clarification'),
        // [cartography] page('7 Dec · Cartography handover', 'context/architect-direction-2026-12-07-operation-cartography'),
        page('5 Dec · Markers and personas', 'context/architect-confirmation-2026-12-05-markers-and-personas'),
        page('5 Dec · Ways of working ratified', 'context/architect-ratification-2026-12-05-ways-of-working'),
        page('5 Dec · Charter undertaking', 'context/architect-direction-2026-12-05-charter-undertaking'),
        page('4 Dec · Charter discussion answers', 'context/architect-interview-2026-12-04-wayfinder-charter'),
        page('3 Dec · Charter proposal', 'context/architect-direction-2026-12-03-charter-proposal'),
        page('1 Dec · ADR-0004 accepted', 'context/architect-acceptance-2026-12-01-adr-0004'),
        page('1 Dec · Wayfinder and Charter', 'context/architect-direction-2026-12-01-wayfinder-and-charter'),
        page('1 Dec · Status, naming, Charter', 'context/architect-interview-2026-12-01'),
        page('1 Dec · Final wording', 'context/architect-direction-2026-12-01-final-wording'),
        page('1 Dec · Principle, views, authorisation', 'context/architect-direction-2026-12-01-principle-views-authorisation'),
        page('1 Dec · Reconciliation', 'context/architect-direction-2026-12-01-reconciliation'),
        page('1 Dec · Coherence', 'context/architect-direction-2026-12-01-coherence'),
        page('1 Dec · Preparation to composition', 'context/architect-direction-2026-12-01-ecosystem-composition'),
        page('1 Dec · Core, Charter and Events', 'context/architect-direction-2026-12-01-core-adapts'),
        page('1 Dec · Research placement', 'context/architect-direction-2026-12-01-research-placement'),
        page('1 Dec · Design handbook brief', 'context/architect-brief-2026-12-01-design-handbook'),
        page('29 Nov · Closeout of preparation', 'context/architect-response-2026-11-29-closeout'),
        page('29 Nov · Strategic design response', 'context/architect-response-2026-11-29-strategic-design'),
      ]),
    ]),
  ]),

  // Listed, not generated: the pages carry `sidebar.order`, which would put the
  // hub last in a generated group.
  group('Design handbook', [
    page('Overview', 'handbook'),
    page('Design from the problem', 'handbook/design-from-the-problem'),
    page('Reasoning and evidence', 'handbook/reasoning-and-evidence'),
    page('Distinctions to preserve', 'handbook/distinctions'),
    page('Design sessions', 'handbook/design-sessions'),
  ]),

  // The three views of ADR-0003 are the first three groups. Assurance holds
  // the registers, whose pages declare the logical architecture view and are
  // listed apart, as the hub does. Evidence is not architecture.
  group('Architecture', [
    page('Overview', 'architecture'),
    group('Problem space: domain decomposition', [
      // RECONCILIATION WITH OPERATION CARTOGRAPHY. The pages of
      // docs/architecture/domain/ are not on this branch's baseline, so they
      // are not listed: an entry for a page that does not exist stops the
      // build. When they land, the navigation check fails until each of them
      // is listed. The reconciliation is then this, and only this:
      //
      //   a. remove the marker `// [cartography] ` wherever it stands in this
      //      file (here, in "Architect's direction" and in Changelog), which
      //      turns the marked lines into entries:
      //        sed -i 's|// \[cartography\] ||' site/src/navigation.mjs
      //   b. delete `{ collapsed: false }` from 'Decomposition of 29 Nov'
      //      below, so that it starts closed like its neighbours;
      //   c. delete this comment;
      //   d. bring the hubs into line (Context, Architecture, Changelog and
      //      the domain architecture's own hub), then run the build and
      //      `npm run check:navigation`.
      //
      // The domain architecture of 7 December comes first and the
      // decomposition of 29 November follows it. That is reading order only.
      // It does not say that either is ratified or superseded, and the labels
      // stay neutral. Domain descriptions and cross-domain material are two
      // groups.
      //
      // [cartography] page('Domain architecture', 'architecture/domain'),
      // [cartography] page('Reconciliation', 'architecture/domain/reconciliation'),
      // [cartography] page('Questions for the Architect (DA)', 'architecture/domain/questions'),
      // [cartography] group('The domains', [
      // [cartography]   page('Strategic coordination', 'architecture/domain/strategic-coordination'),
      // [cartography]   page('Operational coordination', 'architecture/domain/operational-coordination'),
      // [cartography]   page('Organisational domain', 'architecture/domain/organisational-domain'),
      // [cartography]   page('Charter domain', 'architecture/domain/charter-domain'),
      // [cartography]   page('Collaborative execution', 'architecture/domain/collaborative-execution'),
      // [cartography]   page('Work context', 'architecture/domain/work-context'),
      // [cartography]   page('Operational awareness', 'architecture/domain/operational-awareness'),
      // [cartography]   page('Generic capabilities', 'architecture/domain/generic-capabilities'),
      // [cartography] ]),
      // [cartography] group('Across the domains', [
      // [cartography]   page('Collaboration catalogue', 'architecture/domain/collaboration-catalogue'),
      // [cartography]   page('Chain of Accountability', 'architecture/domain/chain-of-accountability'),
      // [cartography]   page('Cross-domain scenarios', 'architecture/domain/scenarios'),
      // [cartography]   page('Interaction semantics', 'architecture/domain/interaction-semantics'),
      // [cartography]   page('Capabilities and realisations', 'architecture/domain/capabilities-and-realisations'),
      // [cartography]   page('Guides, signposts, signals, guards', 'architecture/domain/behavioural-influence'),
      // [cartography]   page('Complementary perspectives', 'architecture/domain/perspectives'),
      // [cartography] ]),
      group(
        'Decomposition of 29 Nov',
        [
          page('Strategic domain decomposition', 'architecture/domain-decomposition'),
          page('Domain language', 'architecture/domain-language'),
        ],
        { collapsed: false },
      ),
    ]),
    // Listed, not generated: the canvas carries `sidebar.order`, which would
    // put the hub last. The canvas template is excluded above.
    group('Semantic boundaries: bounded contexts', [
      page('Overview', 'architecture/contexts'),
      page('Mission Coordination', 'architecture/contexts/mission-coordination'),
    ]),
    group('Solution space: logical architecture', [
      page('Logical architecture', 'architecture/logical-architecture'),
      page('Charter', 'architecture/charter'),
      page('Domain-to-responsibility mapping', 'architecture/domain-responsibility-mapping'),
      page('Coordination semantics', 'architecture/coordination-semantics'),
    ]),
    group('Assurance', [
      page('Quality attributes (QA)', 'architecture/quality-attributes'),
      page('Invariants (INV)', 'architecture/invariants'),
      page('Acceptance scenarios (AS)', 'architecture/acceptance-scenarios'),
      page('Assurance and human governance', 'architecture/assurance'),
    ]),
    group('Evidence', [
      page('Implementation evidence', 'architecture/observed-implementation'),
      // The research collection is kept in the repository and is not published
      // on the site (the Architect's decision of 2026-12-01). This is the one
      // link to it; it is evidence, not architecture.
      external(
        'Research evidence (external, on GitHub)',
        'https://github.com/spec-kitty/wayfinder/tree/main/docs/research/',
      ),
    ]),
  ]),

  // Listed, not generated: the template is not a record, and the labels are short.
  group('Decision Records', [
    page('Overview', 'adr'),
    page('ADR-0001 Authority and lifecycle', 'adr/0001-architectural-authority-and-knowledge-lifecycle'),
    page('ADR-0002 Founding logical architecture', 'adr/0002-founding-logical-architecture'),
    page('ADR-0003 Scope, authority and views', 'adr/0003-wayfinder-scope-authority-and-views'),
    page('ADR-0004 Core adapts', 'adr/0004-core-adapts-to-the-intended-charter-and-events-contracts'),
  ]),

  group('Plans', [
    page('Overview', 'plans'),
    group(
      'Direction and order of work',
      [
        page('Strategic direction', 'plans/strategic-direction'),
        page('Roadmap', 'plans/roadmap'),
        page('Charter dependencies', 'plans/charter-integration-dependencies'),
        page('Composition experiment', 'plans/composition-experiment'),
        page('Architectural elaboration', 'plans/architectural-elaboration'),
      ],
      { collapsed: false },
    ),
    group('Open questions', [
      page('Open decisions (D-01 to D-16)', 'plans/open-decisions'),
      page('Design session companion (1 to 7)', 'plans/design-sessions'),
      page('Discussion agenda (C1 to C8)', 'plans/discussion-agenda'),
      page('Rulings and uncertainties (C-01 to C-25)', 'plans/strategic-design-conflicts'),
    ]),
    // Listed, not generated: the order is the reading order of the folder's hub.
    group('Charter composition', [
      page('Overview', 'plans/charter-composition'),
      page('Reconciliation', 'plans/charter-composition/reconciliation'),
      page('Terms and boundaries', 'plans/charter-composition/terms-and-boundaries'),
      page('Discovery and elicitation', 'plans/charter-composition/discovery-and-elicitation'),
      page('Scenarios', 'plans/charter-composition/scenarios'),
      page('Candidate guarantees', 'plans/charter-composition/candidate-guarantees'),
      page('Research correlation', 'plans/charter-composition/research-correlation'),
      page('What the interview showed', 'plans/charter-composition/interview-insights'),
      page('Participation and authority', 'plans/charter-composition/participation-and-authority'),
      page('Questions and approaches (CQ)', 'plans/charter-composition/questions-and-approaches'),
    ]),
    group('Records of how these pages were made', [
      page('Strategic design validation', 'plans/strategic-design-validation'),
      page('Elaboration inputs', 'plans/elaboration-inputs'),
    ]),
  ]),

  folder('Operations', 'operations'),

  // Newest first. A new entry goes directly under Overview.
  group('Changelog', [
    page('Overview', 'changelog'),
    page('2026-12-07 Site navigation', 'changelog/2026-12-07-site-navigation'),
    // [cartography] page('2026-12-07 Domain architecture', 'changelog/2026-12-07-domain-architecture'),
    page('2026-12-03 Charter proposal and composition', 'changelog/2026-12-03-charter-proposal-and-composition'),
    page('2026-12-01 Strategic direction', 'changelog/2026-12-01-strategic-direction'),
    page('2026-12-01 Design handbook', 'changelog/2026-12-01-design-handbook'),
    page('2026-11-29 Strategic domain design', 'changelog/2026-11-29-strategic-domain-design'),
    page('2026-11-29 Publication', 'changelog/2026-11-29-publication'),
    page('2026-11-29 Architectural inception', 'changelog/2026-11-29-architectural-inception'),
  ]),
];

/**
 * Route middleware for Starlight, registered in ../astro.config.mjs. The
 * "previous" and "next" links at the foot of a page follow the sidebar. Two
 * things about this sidebar would mislead a reader there, and this corrects
 * both. Links a page sets for itself are left alone.
 *
 *   - The sidebar holds an external link. The page before it would send its
 *     reader off the site, and the reading order would stop there. A previous
 *     or next link that is external is replaced by the nearest page in the
 *     same direction.
 *   - A hub is labelled 'Overview'. At the foot of a page of another group
 *     that says nothing, so the link shows the name of the hub's group.
 *
 * @param {{ locals: { starlightRoute: any } }} context
 */
export function onRequest(context) {
  const route = context.locals.starlightRoute;
  const isExternal = (/** @type {any} */ link) => /^[a-z][a-z0-9+.-]*:/i.test(link.href) || link.href.startsWith('//');
  /** @type {{ link: any, groupLabel: string | undefined }[]} */
  const links = [];
  const collect = (/** @type {any[]} */ entries, /** @type {string | undefined} */ groupLabel) => {
    for (const entry of entries) {
      if (entry.type === 'link') links.push({ link: entry, groupLabel });
      else if (entry.type === 'group') collect(entry.entries, entry.label);
    }
  };
  collect(route.sidebar, undefined);
  const at = links.findIndex(({ link }) => link.isCurrent);
  if (at === -1) return;
  const pages = (/** @type {typeof links} */ list) => list.filter(({ link }) => !isExternal(link));
  const named = (/** @type {typeof links[number] | undefined} */ found) =>
    found && found.link.label === 'Overview' && found.groupLabel ? { ...found.link, label: found.groupLabel } : found?.link;
  const fix = (/** @type {'prev' | 'next'} */ side, /** @type {typeof links[number] | undefined} */ neighbour, /** @type {typeof links} */ beyond) => {
    const shown = route.pagination[side];
    // Only a link that follows the sidebar is touched: one a page set for itself differs from its neighbour.
    if (!shown || !neighbour || shown.href !== neighbour.link.href) return;
    route.pagination[side] = named(isExternal(shown) ? pages(beyond)[0] : neighbour);
  };
  fix('prev', links[at - 1], links.slice(0, Math.max(at - 1, 0)).reverse());
  fix('next', links[at + 1], links.slice(at + 2));
}
