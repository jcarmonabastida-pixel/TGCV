import { describe, it, expect } from 'vitest';
import { destination, exploreRoutes, investigateRoutes, learnRoutes, experimentRoutes, homeRoutes } from './site-navigation';
import { exploreContent } from './explore-content';
describe.each(['es', 'en'] as const)('PT1.2 %s', (lang) => {
  it('links all available destinations and keeps Connect pending', () => {
    for (const [section, routes] of [['explore', exploreRoutes], ['investigate', investigateRoutes], ['learn', learnRoutes], ['experiment', experimentRoutes], ['demo', experimentRoutes]] as const) {
      expect(destination(section, lang, 'pending')).toEqual({ href: routes[lang], 'aria-description': undefined });
    }
    expect(destination('connect', lang, 'pending')).toEqual({ href: homeRoutes[lang], 'aria-description': 'pending' });
  });
  it('keeps the operation fixed and distinguishes the dependency and accessibility', () => {
    const [a, b] = exploreContent[lang].environments;
    expect(a[1]).toBe(b[1]);
    expect(a[2]).not.toBe(b[2]);
    expect(a[3]).not.toBe(b[3]);
  });
  it('distinguishes four assessment questions', () => {
    expect(new Set(exploreContent[lang].assessment.map((row) => row[1])).size).toBe(4);
  });
});
