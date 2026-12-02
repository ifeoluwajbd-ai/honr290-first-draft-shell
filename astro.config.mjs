import { defineConfig } from 'astro/config';

export default defineConfig({
  site: process.env.PUBLICATION_ORIGIN || undefined,
  publicDir: './.prototype-input/public',
  outDir: './prototype',
  build: { format: 'directory', inlineStylesheets: 'always' },
  output: 'static',
});
