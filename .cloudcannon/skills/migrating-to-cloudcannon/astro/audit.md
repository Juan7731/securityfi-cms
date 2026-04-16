# Audit (Astro)

Analyze the site before making any changes. Start by running the audit script to gather data automatically:

```bash
bash .cloudcannon/skills/migrating-to-cloudcannon/scripts/audit-astro.sh .
```

This runs Gadget detection and collects project metadata. Use its output as a starting point, then fill in the sections below with findings that require judgment. Output lives in the project's `migration/audit.md`.

## 1. Astro version and dependencies

- Astro version (check `package.json`)
- Framework integrations and versions (React, Vue, Svelte, Solid). Flag Vue/Svelte/Solid components -- these throw runtime errors in editable regions.
- CSS framework (Tailwind, etc.)
- Markdown processing: remark/rehype plugins, MDX support (`@astrojs/mdx`)
- Package manager (npm, pnpm, yarn) and any lockfile present
- Node version requirements (`.nvmrc`, `engines` in `package.json`)
- **Astro 4 upgrade decision**: If the site is on Astro 4 or older, ask the user whether they want to upgrade to Astro 5+ before proceeding.

## 2. Content collections

Read `src/content.config.ts` (Astro 5+) or `src/content/config.ts` (older versions). For each collection:

- **Name** as exported in `collections`
- **Loader** type: `glob({ pattern, base })`, `file()`, or legacy folder-based
- **Content structure**: flat files (`post.md`) or folder-per-post (`post/index.md`). Flag folder-per-post as a candidate for flattening
- **Base directory** and glob pattern
- **Schema fields** with Zod types, defaults, and optionality
- **File naming conventions** (e.g. `-index.md` for listing page metadata)
- **How it's consumed**: `getCollection()`, `getEntry()`, or helper functions wrapping these
- **Body content usage**: Is the markdown file rendered as page, or used only for its data?

Also check for data files outside collections (JSON, YAML in `src/config/` or similar).

## 3. Pages and routing

Map every page route in `src/pages/` and how it gets its data:

- **Static pages** (`index.astro`, `about.astro`) and which collection/data they read
- **Dynamic routes** (`[slug].astro`, `[...path].astro`) and their `getStaticPaths()` logic
- **Pagination routes** using `paginate()`
- **Taxonomy routes** (tags, categories)

## 4. Layouts and components

Document the component hierarchy:

- **Base layout** — what it wraps (head, header, footer, default slot)
- **Page-level layouts** — which pages use them, what props they expect
- **Partials** that render shared sections
- **Interactive islands** — components with `client:*` directives
- **Shortcode components** auto-imported for MDX

Flag components that are good candidates for visual editing vs. those better suited to the data panel.

Also flag **image handling patterns**: does a component use `<Image>` or `<Picture>` from `astro:assets` (optimized) or plain `<img>` (static)?

Also flag **hardcoded text in page templates** as source editable candidates.

### Classifying static pages: source editables vs. content collection

For each static `.astro` page, count the distinct data-driven sections. Pages with **3+ sections of repeated or structured components** are candidates for extracting into a `src/content/pages/` content collection.

Produce a clear classification for each static page:

- **Source editables** -- page has a few pieces of hardcoded text in a fixed layout
- **Content collection entry** -- page has structured/repeated data that editors need CRUD control over
- **Reusable page type** -- the page's rendering pattern could support creating new pages from the CMS

## 5. Build pipeline

Check `package.json` scripts and `astro.config.mjs`:

- The `build` script
- Pre-build scripts (theme generation, search index generation, JSON data generation)
- `astro.config.mjs` settings: `output` mode, `trailingSlash`, `build.format`, `site`, `base`
- Environment variables the build depends on
- Integrations registered in `astro.config.mjs`

## 6. Visual diff baseline (optional)

If the user opts in, capture the baseline after confirming the site builds but before any code changes:

```bash
node visual-diff.mjs capture <site-dir>
```

## 7. Flags and special patterns

Note anything that needs special handling in later phases:

- Non-standard content paths or file naming conventions
- Content that references other content by string rather than ID
- Computed/derived pages (taxonomies, pagination)
- SSG-specific markdown extensions
- Existing CMS or deployment configuration (`.sitepins/`, `netlify.toml`, `vercel.json`)
- `set:html` directives in templates
- **Styled HTML in content fields** — flag fields that contain inline HTML with CSS classes
- **Inline HTML in markdown content that has no markdown equivalent** — scan `.md` content files for HTML blocks like `<figure>`, `<video>`, `<details>`, `<iframe>`
- **Astro version impacts on migration**: Astro 4 vs Astro 5+ affects multiple migration decisions
