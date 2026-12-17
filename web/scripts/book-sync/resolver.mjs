import { posix } from 'node:path';

export function resolveReference(source, target, catalog) {
  if (/^https?:\/\//i.test(target) || /^mailto:/i.test(target)) return { status: 'external', target };
  if (/^[a-z][a-z0-9+.-]*:/i.test(target) || target.startsWith('//')) return { status: 'unauthorized', target };
  const split = target.indexOf('#');
  const rawPath = split < 0 ? target : target.slice(0, split);
  const fragment = split < 0 ? '' : target.slice(split + 1);
  let path, anchor;
  try {
    path = rawPath ? posix.normalize(posix.join(posix.dirname(source), decodeURIComponent(rawPath))) : source;
    anchor = decodeURIComponent(fragment);
  } catch { return { status: 'pending_review', target }; }
  if (rawPath.startsWith('/') || !path.startsWith('05_ASSETS/TRANSFORMATIONAL_VALUE/')) return { status: 'unauthorized', target };
  const entry = catalog.get(path);
  if (!entry?.route) return { status: 'pending_review', target, path };
  const mapped = anchor ? entry.anchorMap?.[anchor] ?? (entry.anchors?.includes(anchor) ? anchor : null) : (entry.defaultAnchor ?? '');
  if (anchor && !mapped) return { status: 'pending_review', target, path };
  return { status: 'resolved', target, path, href: entry.route + (mapped ? '#' + mapped : '') };
}
