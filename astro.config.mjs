import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import editableRegions from '@cloudcannon/editable-regions/astro-integration';
import { load as yamlLoad } from 'js-yaml';

/** Vite-plugin: mahdollistaa YAML-tiedostojen importin (.yaml/.yml) */
const yamlPlugin = {
  name: 'yaml',
  transform(src, id) {
    if (/\.(yaml|yml)$/.test(id)) {
      return {
        code: `export default ${JSON.stringify(yamlLoad(src))}`,
        map: null,
      };
    }
  },
};

export default defineConfig({
  site: 'https://securityfi.fi',
  trailingSlash: 'always',
  integrations: [
    editableRegions(),
    mdx(),
    sitemap({
      filter: (page) => !page.includes('/404/'),
      changefreq: 'weekly',
      lastmod: new Date(),
      priority: 0.8,
    }),
  ],
  vite: {
    plugins: [tailwindcss(), yamlPlugin],
  },
});
