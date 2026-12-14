import { describe, it, expect } from 'vitest';
import { destination, exploreRoutes } from './site-navigation';
import { exploreContent } from './explore-content';
describe.each(['es', 'en'] as const)('PT1.2 %s', (lang) => {
  it('links only the available destination', () => {
    expect(destination('explore', lang, 'pending')).toEqual({ href: exploreRoutes[lang] });
    expect(destination('demo', lang, 'pending')['aria-description']).toBe('pending');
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
