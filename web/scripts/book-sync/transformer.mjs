import { walk } from './parser.mjs';

// Preserve original Markdown bytes except explicitly approved positional edits.
export function transformDocument(doc, { title, edits = [], headingAnchors = true }) {
  const changes = [...edits];
  if (headingAnchors) for (const section of doc.sections) {
    changes.push({ start: section.offset, end: section.offset, replacement: '<a id="' + section.anchor + '"></a>\n\n' });
  }
  let body = doc.body;
  let boundary = body.length;
  for (const edit of changes.sort((a, b) => b.start - a.start || b.end - a.end)) {
    if (!Number.isInteger(edit.start) || !Number.isInteger(edit.end) || edit.start < 0 ||
        edit.end < edit.start || edit.end > boundary || typeof edit.replacement !== 'string') {
      throw new Error('Invalid or overlapping transformation');
    }
    body = body.slice(0, edit.start) + edit.replacement + body.slice(edit.end);
    boundary = edit.start;
  }
  if (typeof title !== 'string' || !title.trim()) throw new Error('Missing approved title');
  return '---\ntitle: ' + JSON.stringify(title) + '\n---\n\n' + body;
}

// Expose link nodes for a later audited, syntax-aware rewrite.
export function linkNodes(tree) {
  return [...walk(tree)].filter(n => ['link', 'image', 'definition'].includes(n.type));
}
