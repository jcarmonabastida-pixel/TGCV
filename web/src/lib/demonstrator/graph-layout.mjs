const point = (x, y) => ({ x, y });
const textWidth = (text, size) => Array.from(text).length * size * 0.68;

export function wrapGraphLabel(text, limit = 22) {
  const lines = [];
  let line = '';
  for (const word of String(text).trim().split(/\s+/u)) {
    const letters = Array.from(word);
    const fragments = [];
    for (let offset = 0; offset < letters.length; offset += limit)
      fragments.push(letters.slice(offset, offset + limit).join(''));
    for (const fragment of fragments) {
      const proposed = line ? line + ' ' + fragment : fragment;
      if (Array.from(proposed).length <= limit) line = proposed;
      else {
        lines.push(line);
        line = fragment;
      }
    }
  }
  if (line) lines.push(line);
  return lines;
}

function measuredNode(node) {
  const label = String(node.label ?? node.id);
  const lines = wrapGraphLabel(label);
  const length = Math.max(
    0,
    ...lines.map((line) => textWidth(line, 14)),
    textWidth(node.typeLabel ?? '', 10),
  );
  const radius =
    node.type === 'state' ? Math.max(28, Math.hypot(length / 2, lines.length * 9) + 10) : 0;
  return {
    ...node,
    label,
    lines,
    radius,
    width: radius ? 2 * radius : Math.max(118, length + 28),
    height: radius ? 2 * radius : Math.max(46, lines.length * 18 + (label === node.id ? 20 : 37)),
  };
}

function anchor(node, toward, margin) {
  const dx = toward.x - node.x;
  const dy = toward.y - node.y;
  const distance = Math.hypot(dx, dy) || 1;
  const ux = dx / distance;
  const uy = dy / distance;
  const extent =
    node.radius || Math.min(node.width / (2 * Math.abs(ux)), node.height / (2 * Math.abs(uy)));
  return point(node.x + ux * (extent + margin), node.y + uy * (extent + margin));
}

const overlaps = (a, b) =>
  Math.abs(a.x - b.x) < (a.width + b.width) / 2 && Math.abs(a.y - b.y) < (a.height + b.height) / 2;

function routing(nodes, links, height) {
  const occupied = [...nodes.values()].map((node) => ({
    ...node,
    width: node.width + 12,
    height: node.height + 12,
  }));
  const counts = new Map();
  for (const link of links) {
    const key = JSON.stringify([link.from, link.to].sort());
    counts.set(key, (counts.get(key) ?? 0) + 1);
  }
  const offsets = new Map();
  return links.flatMap((link) => {
    const from = nodes.get(link.from);
    const to = nodes.get(link.to);
    if (!from || !to) return [];
    const key = JSON.stringify([link.from, link.to].sort());
    const occurrence = offsets.get(key) ?? 0;
    offsets.set(key, occurrence + 1);
    const offset = (occurrence - (counts.get(key) - 1) / 2) * 44;
    const dx = to.x - from.x;
    const dy = to.y - from.y;
    const distance = Math.hypot(dx, dy) || 1;
    const direction = link.from <= link.to ? 1 : -1;
    const normal =
      dx || dy ? point((-dy / distance) * direction, (dx / distance) * direction) : point(0, -1);
    const middle = point((to.x + from.x) / 2, (to.y + from.y) / 2);
    const control = point(middle.x + normal.x * offset, middle.y + normal.y * offset);
    const start = anchor(from, control, link.bidirectional ? 8 : 1);
    const end = anchor(to, control, 8);
    const loop = link.from === link.to || (dx === 0 && dy === 0);
    const lift = from.y - from.height / 2 - 39 - occurrence * 25;
    const path = loop
      ? `M${from.x - 19},${from.y - from.height / 2} C${from.x - 57},${lift - 18} ${from.x + 57},${lift - 18} ${from.x + 19},${from.y - from.height / 2 - 7}`
      : `M${start.x},${start.y} Q${control.x},${control.y} ${end.x},${end.y}`;
    const labelPoint = loop
      ? point(from.x, lift)
      : point((middle.x + control.x) / 2, (middle.y + control.y) / 2);
    const tangent = point(dx / distance, dy / distance);
    const separation = (box) => Math.hypot(box.x - labelPoint.x, box.y - labelPoint.y);
    const dimensions = (lines) => ({
      width: Math.max(18, ...lines.map((line) => textWidth(line, 12))) + 14,
      height: Math.max(22, lines.length * 15 + 8),
    });
    const nearby = ({ width, height }) =>
      [16, -16, 29, -29, 46, -46, 70, -70, 96, -96]
        .flatMap((away) =>
          [0, -25, 25, -49, 49].map((along) => ({
            x: Math.max(width / 2 + 8, labelPoint.x + normal.x * away + tangent.x * along),
            y: Math.max(height / 2 + 8, labelPoint.y + normal.y * away + tangent.y * along),
            width,
            height,
          })),
        )
        .sort((a, b) => separation(a) - separation(b))
        .find((box) => !occupied.some((obstacle) => overlaps(box, obstacle)));
    let name = wrapGraphLabel(link.label ?? link.type, 26);
    let labelBox = nearby(dimensions(name));
    if (link.compactLabel && (!labelBox || separation(labelBox) > 46)) {
      const compact = wrapGraphLabel(link.compactLabel, 26);
      const positioned = nearby(dimensions(compact));
      if (positioned && (!labelBox || separation(positioned) < separation(labelBox))) {
        name = compact;
        labelBox = positioned;
      }
    }
    if (!labelBox) {
      const size = dimensions(name);
      height += size.height + 8;
      labelBox = {
        x: Math.max(size.width / 2 + 8, labelPoint.x),
        y: height,
        ...size,
      };
    }
    occupied.push(labelBox);
    return [{ ...link, path, labelBox, lines: name, labelPoint }];
  });
}

export function graphLayout(elements, links, overrides, graph = {}) {
  const measured = (graph.universe ?? elements).map(measuredNode);
  const universeLinks = graph.universeLinks ?? links;
  const ids = new Set(measured.map(({ id }) => id));
  const liveLinks = universeLinks.filter(({ from, to }) => ids.has(from) && ids.has(to));
  const layers = new Map();
  if (graph.typeOrder) {
    for (const node of measured)
      layers.set(
        node.id,
        Math.max(
          0,
          graph.typeOrder.findIndex((group) => group.includes(node.type)),
        ),
      );
  } else {
    const incoming = new Set(
      liveLinks
        .filter((edge) => edge.from !== edge.to && !edge.bidirectional)
        .map((edge) => edge.to),
    );
    const roots = measured.filter((node) => !incoming.has(node.id)).map((node) => node.id);
    if (!roots.length && measured.length) roots.push(measured[0].id);
    for (const id of roots) layers.set(id, 0);
    for (const id of roots) {
      for (const edge of liveLinks) {
        if (edge.from !== id || layers.has(edge.to)) continue;
        layers.set(edge.to, layers.get(id) + 1);
        roots.push(edge.to);
      }
    }
  }
  const bands = new Map();
  for (const node of measured) {
    const layer = Math.min(7, layers.get(node.id) ?? 0);
    if (!bands.has(layer)) bands.set(layer, []);
    bands.get(layer).push(node);
  }
  const bandsInOrder = [...bands].sort(([a], [b]) => a - b).map(([, nodes]) => nodes);
  const totalHeight = (nodes) => nodes.reduce((height, node) => height + node.height + 30, 0);
  const height = Math.max(250, ...bandsInOrder.map(totalHeight)) + 48;
  const positions = new Map();
  let horizontal = 38;
  for (const band of bandsInOrder) {
    const width = Math.max(...band.map((node) => node.width));
    let vertical = (height - totalHeight(band)) / 2;
    for (const node of band) {
      const override = Object.hasOwn(overrides, node.id) ? overrides[node.id] : null;
      const x = Number.isSafeInteger(override?.x)
        ? Math.max(node.width / 2 + 8, override.x)
        : horizontal + width / 2;
      const y = Number.isSafeInteger(override?.y)
        ? Math.max(node.height / 2 + 28, override.y)
        : vertical + (node.height + 30) / 2;
      positions.set(node.id, { ...node, x, y });
      vertical += node.height + 30;
    }
    horizontal += width + 76;
  }
  const nodes = new Map(elements.map((node) => [node.id, { ...positions.get(node.id), ...node }]));
  const edges = routing(nodes, links, height);
  return {
    nodes,
    edges,
    width: Math.max(
      270,
      ...[...positions.values()].map((node) => node.x + node.width / 2 + 48),
      ...edges.map(({ labelBox }) => labelBox.x + labelBox.width / 2 + 16),
    ),
    height: Math.max(
      height,
      ...[...positions.values()].map((node) => node.y + node.height / 2 + 26),
      ...edges.map(({ labelBox }) => labelBox.y + labelBox.height / 2 + 16),
    ),
  };
}
