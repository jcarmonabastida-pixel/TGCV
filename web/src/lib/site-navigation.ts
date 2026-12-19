export const sections = ['explore', 'investigate', 'learn', 'experiment', 'connect'] as const;
export type SectionId = (typeof sections)[number];
export const homeRoutes = { es: '/', en: '/en/' } as const;
export type Locale = keyof typeof homeRoutes;
export type RoutePair = Record<Locale, string>;
export const languages = { es: 'Español', en: 'English' };
export const site = {
  es: {
    identity: ['Transformaciones Generativas', 'y Construcción de Valor'],
    navigation: {
      explore: 'Explora',
      investigate: 'Investiga',
      learn: 'Aprende',
      experiment: 'Experimenta',
      connect: 'Conecta',
    },
    learning: ['Fundamentos', 'Cursos y guías', 'Lecturas'],
    open: 'Abrir menú de navegación',
    close: 'Cerrar menú de navegación',
    primary: 'Navegación principal',
    learn: 'Mostrar opciones de Aprende',
    language: 'Idioma',
    description:
      'Un programa de investigación aplicada e innovación que explora cómo ampliar las posibilidades de transformación de los sistemas puede contribuir a la construcción de valor.',
    discover: 'Descubre TGCV',
    research: 'Investigación abierta y software',
    legal: ['Aviso legal y condiciones de uso', 'Privacidad', 'Cookies y almacenamiento'],
    licenses: [
      'Licencia de contenidos de investigación',
      'Licencias de software',
      'Licencias y atribuciones de terceros',
    ],
  },
  en: {
    identity: ['Generative Transformations', 'and Value Construction'],
    navigation: {
      explore: 'Explore',
      investigate: 'Investigate',
      learn: 'Learn',
      experiment: 'Experiment',
      connect: 'Connect',
    },
    learning: ['Foundations', 'Courses and guides', 'Readings'],
    open: 'Open navigation menu',
    close: 'Close navigation menu',
    primary: 'Main navigation',
    learn: 'Show Learn options',
    language: 'Language',
    description:
      'A programme of applied research and innovation exploring how expanding the transformations available to systems may contribute to value construction.',
    discover: 'Discover TGCV',
    research: 'Open Research & Software',
    legal: ['Legal notice and terms of use', 'Privacy', 'Cookies and storage'],
    licenses: [
      'Research Content License',
      'Software Licenses',
      'Third-Party Licenses & Attributions',
    ],
  },
};

// All five principal destinations have a localized pair; retain the shared fallback contract.
export const exploreRoutes = { es: '/explora/', en: '/en/explore/' } as const;
export const investigateRoutes = { es: '/investiga/', en: '/en/investigate/' } as const;
export const learnRoutes = { es: '/aprende/', en: '/en/learn/' } as const;
export const experimentRoutes = { es: '/experimenta/', en: '/en/experiment/' } as const;
export const connectRoutes = { es: '/conecta/', en: '/en/connect/' } as const;
export const available = { explore: exploreRoutes, investigate: investigateRoutes, learn: learnRoutes, experiment: experimentRoutes, connect: connectRoutes };
const destinations: Partial<Record<SectionId | 'demo', RoutePair>> = { ...available, demo: experimentRoutes };
export function destination(id: SectionId | 'demo', lang: Locale, pending: string) {
  const pair = destinations[id];
  return { href: pair?.[lang] ?? homeRoutes[lang], 'aria-description': pair ? undefined : pending };
}

export const participationRoutes = { es: '/library/guides/participation-ecosystem/', en: '/en/library/guides/participation-ecosystem/' } as const;
export const contributionRoutes = { es: '/library/guides/contribution/', en: '/en/library/guides/contribution/' } as const;

// Legal drafts are accessible only in Astro development until production approval.
export { legalAvailable } from '../../legal-availability.mjs';
export const legalRoutes = (lang: Locale) => {
  const base = (lang === 'en' ? '/en' : '') + '/library/legal/';
  return { terms: base + 'terms/', privacy: base + 'privacy/', storage: base + 'storage/', licensing: base + 'licensing/' };
};
