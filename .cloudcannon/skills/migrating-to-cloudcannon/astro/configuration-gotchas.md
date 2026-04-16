# Configuration Gotchas (Astro)

Common patterns and pitfalls discovered during Astro migrations.

## Configure icon fields as select inputs

When a template uses an icon library (e.g. `astro-icon` with Iconify sets like `tabler:*`), configure the `icon` input as a `select` with `allow_create: true` rather than a plain `text` field.

1. Grep the content files for every unique `icon:` value used in the template.
2. Add them as object values with `name` (human-readable label) and `id` (the actual Iconify value).
3. Set `value_key: id` so the stored value is the Iconify ID.
4. Set `allow_create: true` so developers can still type custom icon names.

### Inline values (fewer than ~20 icons)

```yaml
_inputs:
  icon:
    type: select
    comment: "Pick an icon or type a custom [Iconify](https://icon-sets.iconify.design/) name"
    options:
      allow_create: true
      value_key: id
      preview:
        text:
          - key: name
      values:
        - name: Rocket
          id: tabler:rocket
        - name: Check
          id: tabler:check
```

### Data file values (~20+ icons)

When there are ~20 or more unique icons, move the list into a data file:

```yaml
data_config:
  icons:
    path: src/data/icons.json

_inputs:
  icon:
    type: select
    options:
      allow_create: true
      value_key: id
      preview:
        text:
          - key: name
      values: data.icons
```

**Common mistake:** Do NOT use `values: data.icons[*].id` — this loses the `name` field. Use `values: data.icons` (the full objects) with `value_key: id`.

## Quote numeric values that map to text inputs

YAML parses bare numbers (`price: 29`) as integers, not strings. If the corresponding CloudCannon input is `type: text`, CC throws "This text input is misconfigured." Fix: either quote the value (`price: "29"`) or configure the input as `type: number`.

## Verify Gadget's `source` path

Agents should never add `source` and should remove it if Gadget generates one. See [configuration.md § Review the generated config](configuration.md#review-the-generated-config).

## Title-derived slugs and `{title|slugify|lowercase}`

CC's `slugify` filter and custom slugify functions may diverge for edge cases (apostrophes, special characters). When they differ, add a frontmatter field with the pre-computed slug value and use it in the CC URL pattern (e.g. `{permalink}`).

**Astro 4 gotcha: `slug` is reserved.** In Astro 4's legacy content collections, the `slug` field is reserved by Astro. Use a different field name like `permalink` instead.

## Folder-per-post content and CC URL placeholders

When content uses a folder-per-post structure (e.g. `blog/01-getting-started/index.md`), CC's `[slug]` placeholder resolves to an empty string. **Preferred fix:** Flatten to flat files. **Fallback:** Add a `slug` field to each content file's frontmatter and use `{slug}` in the CC URL pattern.

## Set `markdown.options.table` when content has Markdown tables

CloudCannon defaults `markdown.options.table` to `false`. If the site's content files already use Markdown table syntax, set this to `true`:

```yaml
markdown:
  engine: commonmark
  options:
    table: true
```

You also need `table: true` in `_editables.content` for the toolbar button. Because CloudCannon treats any omitted `_editables` key as `false` once you define one, you must re-declare all defaults:

```yaml
_editables:
  content:
    blockquote: true
    bold: true
    bulletedlist: true
    format: p h1 h2 h3 h4 h5 h6
    image: true
    italic: true
    link: true
    numberedlist: true
    removeformat: true
    snippet: true
    table: true
```

## Rich text input toolbar options follow the same "omitted = false" rule

When configuring `type: html` inputs with `options.styles` for editor CSS, always include the inline formatting defaults alongside it:

```yaml
_inputs:
  title:
    type: html
    options:
      styles: .cloudcannon/styles/editor.css
      allow_custom_markup: true
      bold: true
      italic: true
      underline: true
      strike: true
      link: true
      removeformat: true
```

## `_enabled_editors` order is the default editor

The first item in `_enabled_editors` is the editor that opens by default. `[data, visual]` opens the data editor; `[visual, data]` opens the visual editor. Page builder collections should almost always have `visual` first.

## `collection_groups` requires matching `collections_config` entries

`collection_groups` only organizes collections already defined in `collections_config` -- it does not create them.

## Always link arrays to structures explicitly

Don't rely on CC's naming-convention heuristic. Use `type: array` with `options.structures` to make the link visible and intentional.

## Array item previews go on `[*]`, not on the array

Target `arrayName[*]` (the item), not `arrayName` (the array itself):

```yaml
_inputs:
  tab_items:
    type: array
  tab_items[*]:
    options:
      preview:
        text:
          - key: name
        icon: tab
```

## Data-only markdown collections

When `.md` files don't build to a page, set `_enabled_editors: [data]` to restrict editing to the data editor.

## TypeScript config files are not CC-editable

Options: leave as-is (document as developer-only), convert to JSON, or hybrid approach.

## Pages collection: including `.astro` pages

```yaml
pages:
  path: src/pages
  icon: wysiwyg
  url: "/[slug]/"
  glob:
    - "*.md"
    - "index.astro"
  _enabled_editors:
    - visual
  disable_add: true
```
