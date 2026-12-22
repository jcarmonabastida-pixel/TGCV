/** @typedef {import('@astrojs/starlight/route-data').StarlightRouteData} Route */
/** @typedef {Route['sidebar'][number]} Entry */

// Match localized paths, not translated labels. The ordinary book preview
// entry and the generated book belong to exactly the same context.
export function documentSpace(pathname) {
  const path = pathname.replace(/^\/en(?=\/)/, '').replace(/\/+$/, '');
  if (/^\/library\/(foundations|research)(\/|$)/.test(path)) return 'library';
  if (/^\/library\/(book|preview\/book)(\/|$)/.test(path)) return 'book';
  if (/^\/library\/guides(\/|$)/.test(path)) return 'guides';
  if (/^\/library\/legal(\/|$)/.test(path)) return 'legal';
  return undefined;
}

/** @param {Entry[]} entries @param {ReturnType<typeof documentSpace>} space @returns {Entry[]} */
export function filterSidebar(entries, space) {
  if (!space) return entries;
  const result = [];
  for (const entry of entries) {
    if (entry.type === 'link') {
      if (documentSpace(entry.href) === space) result.push(entry);
    } else {
      const children = filterSidebar(entry.entries, space);
      if (children.length) result.push({ ...entry, entries: children });
    }
  }
  return result;
}

/** @param {Route} route @param {string} pathname */
export function scopeDocumentNavigation(route, pathname) {
  const space = documentSpace(pathname);
  if (!space) return;
  route.sidebar = filterSidebar(route.sidebar, space);
  // Respect Starlight's existing frontmatter pagination overrides and order,
  // but do not expose adjacent pages in a different documentary context.
  const { prev, next } = route.pagination;
  route.pagination = {
    prev: prev && documentSpace(prev.href) === space ? prev : undefined,
    next: next && documentSpace(next.href) === space ? next : undefined,
  };
}
