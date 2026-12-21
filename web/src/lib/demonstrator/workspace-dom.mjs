const region = (element) => element.dataset.region;
const sameTag = (left, right) => left?.tagName === right.tagName;
const hasRegions = (container) =>
  container.children.length > 0 && [...container.children].every(region);

function reconcileRegions(node, previous, next) {
  const sources = new Map([...previous.children].map((element) => [region(element), element]));
  const mounted = new Map([...node.children].map((element) => [region(element), element]));
  [...next.children].forEach((incoming, index) => {
    const key = region(incoming);
    const prior = sources.get(key);
    let current = mounted.get(key);
    if (!sameTag(current, incoming) || !prior) {
      current?.remove();
      current = incoming.cloneNode(true);
    } else if (prior.outerHTML !== incoming.outerHTML) {
      if (hasRegions(prior) && hasRegions(incoming)) {
        for (const { name } of prior.attributes)
          if (!incoming.hasAttribute(name)) current.removeAttribute(name);
        for (const { name, value } of incoming.attributes)
          if (prior.getAttribute(name) !== value) current.setAttribute(name, value);
        reconcileRegions(current, prior, incoming);
      } else {
        const updated = incoming.cloneNode(true);
        current.replaceWith(updated);
        current = updated;
      }
    }
    if (node.children[index] !== current) node.insertBefore(current, node.children[index] ?? null);
    mounted.delete(key);
  });
  for (const removed of mounted.values()) removed.remove();
}

export function workspaceRenderer(panel) {
  let previous;
  let previousHtml;
  return (html, sameCase) => {
    if (sameCase && html === previousHtml) return;
    const template = panel.ownerDocument.createElement('template');
    template.innerHTML = html;
    const next = template.content;
    if (sameCase && previous && hasRegions(previous) && hasRegions(next)) {
      reconcileRegions(panel, previous, next);
    } else {
      panel.replaceChildren(next.cloneNode(true));
    }
    previous = next;
    previousHtml = html;
  };
}
