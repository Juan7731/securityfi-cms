# Page Building (Astro)

Guidance for creating content-backed pages and array-based page builders in Astro sites migrating to CloudCannon.

## Creating a pages collection from hardcoded pages

Many templates have **no content-backed pages** -- all page data is hardcoded directly in `.astro` templates. The audit identifies these pages as content collection candidates when they have 3+ sections of structured or repeated components (card lists, timelines, feature grids). See [audit.md § Classifying static pages](audit.md#classifying-static-pages-source-editables-vs-content-collection).

### When this applies

- Static `.astro` pages with structured data (arrays of cards, timeline entries, hero sections with multiple fields) that editors need CRUD control over
- Source editables aren't sufficient because editors need to add, remove, or reorder items -- not just edit text in place
- The template has multiple static pages that should be editable, making a `pages` collection worthwhile
- **Default toward content-backed pages** unless you have a concrete reason not to.

### Steps

1. **Create `src/content/pages/`** and add a `.md` file for each page. Extract the hardcoded data from the `.astro` template into YAML frontmatter. Add `_schema: <key>` to each file so CloudCannon matches the correct schema.

2. **Add a `pagesCollection`** to the content config with a `z.union` schema covering all page types. Place the most specific schemas first in the union.

3. **Update each `.astro` page** in `src/pages/` to fetch its data from the collection instead of hardcoding it:

```astro
---
import { getEntry } from "astro:content";
const page = await getEntry("pages", "projects");
const { sections } = page.data;
---
```

4. **Add a catch-all route** at `src/pages/[...slug].astro` to serve pages created from the CMS.

```astro
---
import { getCollection, render } from "astro:content";
import BaseLayout from "../layouts/BaseLayout.astro";
import BlockRenderer from "../components/BlockRenderer.astro";

export async function getStaticPaths() {
  const pages = await getCollection("pages");
  return pages.map((page) => ({
    params: { slug: page.id === "index" ? undefined : page.id },
    props: { page },
  }));
}

const { page } = Astro.props;
const { Content } = await render(page);
const data = page.data;
---

<BaseLayout title={data.title}>
  {data.content_blocks ? (
    <div
      data-editable="array"
      data-prop="content_blocks"
      data-component-key="_type"
    >
      {data.content_blocks.map((block) => (
        <BlockRenderer block={block} />
      ))}
    </div>
  ) : (
    <article class="prose prose-lg max-w-[750px]">
      <Content />
    </article>
  )}
</BaseLayout>
```

### CC collection config

```yaml
pages:
  path: src/content/pages
  url: "/[slug]/"
  icon: wysiwyg
  _enabled_editors:
    - visual
    - data
  schemas:
    default:
      path: .cloudcannon/schemas/page.md
      name: Page
    page_builder:
      path: .cloudcannon/schemas/page-builder.md
      name: Page Builder
      new_preview_url: /services/
  add_options:
    - name: Page
      schema: default
      icon: wysiwyg
      editor: content
    - name: Page Builder
      schema: page_builder
      icon: dashboard
```

## Array-based page builder

A schema with a `content_blocks` array lets editors assemble pages from reusable blocks in any order.

**When to use it**: When the site has 3+ reusable block components (heroes, banners, features, CTAs, testimonials, rich text). Fewer than 3 blocks doesn't justify the added complexity.

For the full structures reference (inline vs split, field completeness, previews, deriving from components), see [../structures.md](../structures.md).

### Schema structure

```yaml
_schema: page_builder
title:
description:
meta_title:
image:
hero_content:
draft: false
content_blocks: []
```

### Zod schema

```typescript
const contentBlock = z.discriminatedUnion("_type", [
  z.object({ _type: z.literal("banner"), title: z.string(), /* ... */ }),
  z.object({ _type: z.literal("features"), items: z.array(/* ... */) }),
  z.object({ _type: z.literal("rich_text"), content: z.string() }),
]);

const pageBuilderSchema = z.object({
  ...commonFields,
  hero_content: z.string().optional(),
  content_blocks: z.array(contentBlock),
});
```

### CC structures

```yaml
_inputs:
  content_blocks:
    type: array
    options:
      structures:
        values_from_glob:
          - /src/components/*.cloudcannon.structure-value.yml
```

### BlockRenderer

Create a `BlockRenderer.astro` component that maps `_type` to the matching widget:

```astro
<!-- BlockRenderer.astro -->
---
import { componentMap } from '~/cloudcannon/componentMap';

const { block } = Astro.props;
const { _type, ...props } = block;
const Component = componentMap[_type as string];
---

{Component && (
  <section data-editable="array-item" data-component={_type} data-id={_type}>
    <Component {...props} />
  </section>
)}
```

Each array item combines two behaviours: `data-editable="array-item"` provides CRUD controls and `data-component` enables component re-rendering. See [visual-editing.md § Page builder blocks](visual-editing.md#page-builder-blocks) for the full visual editing setup.
