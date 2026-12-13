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
      components: { SiteTitle: './src/components/layout/StarlightTitle.astro' },
      favicon: '/favicon.svg',
      head: [
        {
          tag: 'link',
          attrs: { rel: 'icon', href: '/favicon.ico', sizes: '16x16 24x24 32x32 48x48' },
        },
        {
          tag: 'link',
          attrs: { rel: 'apple-touch-icon', href: '/apple-touch-icon.png', sizes: '180x180' },
        },
      ],
    }),
  ],
});
