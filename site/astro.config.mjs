// @ts-check
import { defineConfig } from 'astro/config';
import { defineDocKittyIntegrations } from '@spec-kitty/doc-toolkit/config';
import { specKittyTheme } from '@spec-kitty/doc-toolkit/themes/spec-kitty/index.ts';

// The knowledge base is the docs/ tree at the repository root; this site/ project
// only renders it. GitHub Pages serves a project site under /<repo>. SITE and BASE
// can be overridden for a local preview at the domain root.
const SITE = process.env.DK_SITE ?? 'https://spec-kitty.github.io';
const BASE = process.env.DK_BASE ?? '/wayfinder';

export default defineConfig({
  site: SITE,
  base: BASE,
  integrations: defineDocKittyIntegrations({
    title: 'Wayfinder',
    description:
      'A compass for architectural evolution: the architectural knowledge repository of the Spec Kitty ecosystem.',
    // MUST equal the site `base` above.
    base: BASE,
    // MUST equal the loader `base` in src/content.config.ts.
    docsDir: '../docs',
    theme: { extends: specKittyTheme, customCss: ['./src/styles/canvas.css'] },
    markua: true,
    // The pages use GitHub alert syntax so they read the same on GitHub and on the site.
    githubAlerts: true,
    // Mermaid renders in the browser: the build has no Chromium, so the toolkit
    // falls back to client rendering.
    diagrams: true,
    indexBasename: ['README'],
    // Probe files of the research evidence (sample packs, scripts, captured outputs) are
    // files, not pages: kept in the repository, not rendered. The gates skip the same folder.
    exclude: ['research/operation-rosetta/probes'],
  }),
});
