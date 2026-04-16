# Snippets (Astro)

Guidance for configuring CloudCannon snippets for MDX components in an Astro site. Read the cross-SSG [snippets overview](../snippets.md) first for CC snippet concepts and reference.

## When this doc applies (MDX path)

This workflow assumes editors use **MDX component tags** in content:

- MDX integration (`@astrojs/mdx`) installed and registered in `astro.config.mjs`
- Content files that use those components are `.mdx` (not `.md`)

**Agent discretion:** A site may start as Markdown-only. Either refactor toward the bullets above when built-in `mdx_*` templates and auto-import are simpler, or keep `.md` and rely on **raw** snippets per [raw.md](../snippets/raw.md).

## Auto-import: keeping import statements out of content

CloudCannon's Content Editor displays the raw file contents. Import statements would be visible to editors. Use an auto-import mechanism so components are available without explicit imports.

### `astro-auto-import`

```bash
npm install astro-auto-import
```

In `astro.config.mjs`, register it **before** the `mdx()` integration:

```javascript
import AutoImport from "astro-auto-import";
import mdx from "@astrojs/mdx";

export default defineConfig({
  integrations: [
    AutoImport({
      imports: [
        "@/shortcodes/Button",
        "@/shortcodes/Notice",
        "@/shortcodes/Youtube",
      ],
    }),
    mdx(),
  ],
});
```

## Workflow: from component to snippet config

For each component used in MDX content:

1. **Find the component source** — check the auto-import config or shortcodes directory
2. **Read its props** — look at the TypeScript interface or function parameters
3. **Check how it's used in content** — self-closing or wrapping content? Uses `client:load`?
4. **Choose the approach**:
   - No `client:load` + self-closing → `mdx_component` template
   - No `client:load` + wraps content → `mdx_paired_component` template
   - Has `client:load` → raw snippet syntax
5. **Write the snippet config** — map props to named_args/models, add `_inputs` for good editor UX

## Handling `client:load` directives

The MDX templates (`mdx_component`, `mdx_paired_component`) don't output `client:load` directives. Use raw snippet syntax to include the directive as literal text.

### Self-closing with `client:load`

```yaml
youtube:
  snippet: '<Youtube client:load [[named_args]] />'
  inline: false
  preview:
    text: YouTube Video
    icon: play_circle
  params:
    named_args:
      parser: key_values
      options:
        models:
          - editor_key: id
            type: string
          - editor_key: title
            type: string
        format:
          root_value_delimiter: '='
          string_boundary:
            - '"'
  _inputs:
    id:
      type: text
      comment: YouTube video ID
```

### Custom template for multiple `client:load` components

```yaml
_snippets_templates:
  astro_client_component:
    snippet: '<[[component_name]] client:load [[named_args]] />'
    params:
      component_name:
        parser: literal
        options:
          literal:
            ref: component_name
      named_args:
        parser: key_values
        options:
          models:
            ref: named_args
          format:
            root_value_delimiter: '='
            string_boundary:
              - '"'
```

Then individual snippets inherit from it:

```yaml
_snippets:
  youtube:
    template: astro_client_component
    definitions:
      component_name: Youtube
      named_args:
        - editor_key: id
          type: string
```

## Nested components (repeating parser)

For nested patterns like `<Tabs><Tab>...</Tab></Tabs>`, use a single snippet with the `repeating` parser. Do NOT define the child as a separate `_snippets` entry. See [../snippets/raw.md § repeating](../snippets/raw.md#repeating--repeat-a-child-pattern-as-array-items).

**Astro-specific note:** Tabs components typically need `client:load` on the parent:

```yaml
tabs:
  snippet: '<Tabs client:load>[[repeating_tabs]]</Tabs>'
  inline: false
  preview:
    text: Tabs
    icon: tab
  _inputs:
    tab_items:
      type: array
    tab_items[*]:
      options:
        preview:
          text:
            - key: name
          icon: tab
    tab_items[*].name:
      type: text
    tab_items[*].tab_content:
      type: markdown
  params:
    repeating_tabs:
      parser: repeating
      options:
        snippet: '<Tab [[named_args]]>[[tab_content]]</Tab>'
        editor_key: tab_items
        default_length: 2
        style:
          output: block
          between: "\n\n"
          block:
            leading: "\n\n"
            trailing: "\n\n"
    named_args:
      parser: key_values
      options:
        models:
          - editor_key: name
            type: string
        format:
          root_value_delimiter: '='
          string_boundary:
            - '"'
    tab_content:
      parser: content
      options:
        editor_key: tab_content
```

## Every MDX component must be accounted for

Every component used in MDX content must either have a `_snippets` entry or the file must be restricted to source/data editor only (`_enabled_editors: [source, data]`). Document rationale for any component not given a snippet.

## Verification

After adding snippet configs:

- [ ] `_snippets` entries exist in `cloudcannon.config.yml`
- [ ] Every component used in MDX content has a corresponding `_snippets` entry
- [ ] Components with `client:load` use raw snippet syntax, not templates
- [ ] `_inputs` are configured for constrained values
- [ ] `astro build` passes cleanly
