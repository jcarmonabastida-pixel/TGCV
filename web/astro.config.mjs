// @ts-check
import { env } from 'node:process';
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  vite: {
    preview: { strictPort: env.TGCV_PLAYWRIGHT_PREVIEW === '1' },
  },
  integrations: [
    starlight({
      title: 'TGCV',
    }),
  ],
});
