import test from 'node:test';
import assert from 'node:assert/strict';
import { documentSpace, filterSidebar, scopeDocumentNavigation } from '../src/lib/document-space.mjs';

const link = (href, isCurrent = false) => ({ type: 'link', href, label: href, isCurrent, attrs: {} });
const group = (label, entries) => ({ type: 'group', label, entries, collapsed: false });
const fixtures = [
  ['/library/foundations/', 'library'],
  ['/library/research/evidence/kgfs/', 'library'],
  ['/library/preview/book/', 'book'],
  ['/library/book/part-01/ch-01/', 'book'],
  ['/library/guides/demonstrator/', 'guides'],
  ['/library/legal/privacy/', 'legal'],
  ['/aprende/lecturas/', undefined],
  ['/library/book-other/', undefined],
];
for (const prefix of ['', '/en']) {
  test('classifies exact section paths ' + (prefix || 'es'), () => {
    for (const [path, space] of fixtures) {
      assert.equal(documentSpace(prefix + path), space);
      assert.equal(documentSpace(prefix + path.slice(0, -1)), space);
    }
  });
  const a = link(prefix + '/library/foundations/');
  const b = link(prefix + '/library/research/evidence/kgfs/');
  const c = link(prefix + '/library/book/part-01/ch-01/', true);
  const d = link(prefix + '/library/guides/demonstrator/');
  const e = link(prefix + '/library/legal/privacy/');
  const bookPreview = link(prefix + '/library/preview/book/');
  const tree = [
    group('F', [a]), group('R', [group('nested', [b])]),
    group('B', [bookPreview, group('Part I', [c])]),
    group('G', [d]), group('L', [e]),
  ];
  test('filters recursive groups without mutating source ' + (prefix || 'es'), () => {
    const original = JSON.stringify(tree);
    assert.deepEqual(filterSidebar(tree, 'library'), tree.slice(0, 2));
    assert.deepEqual(filterSidebar(tree, 'book'), [tree[2]]);
    assert.deepEqual(filterSidebar(tree, 'guides'), [tree[3]]);
    assert.deepEqual(filterSidebar(tree, 'legal'), [tree[4]]);
    assert.equal(JSON.stringify(tree), original);
    assert.equal(filterSidebar(tree, 'book')[0].entries[1].entries[0].isCurrent, true);
    assert.equal(filterSidebar(tree.slice(0, 4), 'legal').length, 0);
  });
  test('pagination respects context and explicit missing links ' + (prefix || 'es'), () => {
    const route = { sidebar: tree, pagination: { prev: b, next: c } };
    scopeDocumentNavigation(route, a.href);
    assert.deepEqual(route.pagination, { prev: b, next: undefined });
    assert.equal(route.sidebar.length, 2);
    const book = { sidebar: tree, pagination: { prev: undefined, next: c } };
    scopeDocumentNavigation(book, bookPreview.href);
    assert.deepEqual(book.pagination, { prev: undefined, next: c });
    const other = { sidebar: tree, pagination: { prev: a, next: e } };
    scopeDocumentNavigation(other, prefix + '/unclassified/');
    assert.equal(other.sidebar, tree);
    assert.deepEqual(other.pagination, { prev: a, next: e });
  });
}
