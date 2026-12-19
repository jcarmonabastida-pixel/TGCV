import { rehypeBookAnchorFidelity } from './book-anchor-fidelity.mjs';
// @ts-check
import { env } from 'node:process';
import { legalAvailable, remarkLegalAvailability } from './legal-availability.mjs';
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import {
  rehypeBookFidelity
} from './book-fidelity-render.mjs';


export default defineConfig({
  markdown: { remarkPlugins: [remarkMath, remarkLegalAvailability], rehypePlugins: [rehypeBookAnchorFidelity, rehypeBookFidelity, [rehypeKatex, { output: 'htmlAndMathml', trust: false, throwOnError: true }]] },
  vite: {
    preview: { strictPort: env.TGCV_PLAYWRIGHT_PREVIEW === '1' },
  },
  integrations: [
    starlight({
      title: 'TGCV',
      defaultLocale: 'root',
      locales: { root: { label: 'Español', lang: 'es' }, en: { label: 'English', lang: 'en' } },
      customCss: ['katex/dist/katex.min.css', './src/styles/starlight.css', './src/styles/book.css'],
      components: {
        SiteTitle: './src/components/layout/StarlightTitle.astro',
        Header: './src/components/layout/StarlightHeader.astro',
        Footer: './src/components/layout/StarlightFooter.astro',
      },
      sidebar: [
        { label: 'Fundamentos', translations: { en: 'Foundations' }, items: [{ slug: 'library/foundations', label: 'Introducción', translations: { en: 'Introduction' } }, { slug: 'library/foundations/systems-thinking' }, { slug: 'library/foundations/systems-engineering' }, { slug: 'library/foundations/transformational-intelligence' }, { slug: 'library/foundations/value-construction' }] },
        { label: 'Investigación', translations: { en: 'Research' }, items: [{ slug: 'library/research', label: 'Introducción', translations: { en: 'Introduction' } }, { slug: 'library/research/vision' }, { slug: 'library/research/concept-core' }, { label: 'Evidencias y preguntas abiertas', translations: { en: 'Evidence and open questions' }, items: [{ ...{ slug: 'library/research/evidence-open-questions' }, label: 'Visión general', translations: { en: 'Overview' } }, { label: 'Fichas de evidencias', translations: { en: 'Evidence sheets' }, items: [{ slug: 'library/research/evidence', label: 'Visión general', translations: { en: 'Overview' } }, { label: 'Fichas nucleares', translations: { en: 'Core studies' }, items: [{ slug: 'library/research/evidence/rust-dynamics' }, { slug: 'library/research/evidence/kgfs' }, { slug: 'library/research/evidence/c10-s' }, { slug: 'library/research/evidence/next2' }, { slug: 'library/research/evidence/urban-mexico' }] }, { label: 'Síntesis temáticas', translations: { en: 'Thematic syntheses' }, items: [{ slug: 'library/research/evidence/software-accessibility' }, { slug: 'library/research/evidence/comparative-evidence' }, { slug: 'library/research/evidence/transformational-intelligence-programme' }, { slug: 'library/research/evidence/empirical-identification' }, { slug: 'library/research/evidence/measurement-traceability' }, { slug: 'library/research/evidence/possibilities-value' }, { slug: 'library/research/evidence/applications-demonstrators' }] }] }] }, { slug: 'library/research/impact-transfer' }, { slug: 'library/research/opportunities' }, { slug: 'library/research/guide' }] },
        { label: 'Guías', translations: { en: 'Guides' }, items: [{ slug: 'library/guides/participation-ecosystem' }, { slug: 'library/guides/contribution' }] },
        { label: 'Valor Transformacional', translations: { en: 'Transformational Value' }, items: [{ slug: 'library/book', label: 'Introducción', translations: { en: 'Introduction' } }, { slug: 'library/book/contents' }, { label: 'Parte I · Comprendiendo las transformaciones', translations: { en: 'Part I · Understanding Transformation' }, items: [{ slug: 'library/book/part-01' }, { slug: 'library/book/part-01/ch-01' }, { slug: 'library/book/part-01/ch-02' }, { slug: 'library/book/part-01/ch-03' }, { slug: 'library/book/part-01/ch-04' }, { slug: 'library/book/part-01/ch-05' }, { slug: 'library/book/part-01/ch-06' }, { slug: 'library/book/part-01/synthesis' }] }, { slug: 'library/book/glossary' }, { slug: 'library/book/references' }] },
        ...(legalAvailable ? [{ label: 'Legal', items: [{ slug: 'library/legal/terms' }, { slug: 'library/legal/privacy' }, { slug: 'library/legal/storage' }, { slug: 'library/legal/licensing' }] }] : []),
      ],
      favicon: '/favicon.svg',
      head: [{"tag":"script","content":"if (/^\\/(en\\/)?library\\/book(?:\\/|$)/.test(location.pathname)) document.documentElement.setAttribute('data-tgcv-book','');"},{"tag":"script","attrs":{"src":"/assets/book-reading.js","defer":true}},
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
