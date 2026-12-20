import { expect, test } from 'vitest';
import { graphLayout, wrapGraphLabel } from './graph-layout.mjs';

const patient = { id: 'E01', type: 'actor', label: 'Paciente o cuidador' };
const desk = { id: 'E03', type: 'actor', label: 'Administración de citas' };
const records = { id: 'E06', type: 'resource', label: 'Sistema de registro' };
const proposal = { id: 'F02', type: 'flow', label: 'Seguimiento diario propuesto' };
const links = [
  { id: 'R02b', from: 'E06', to: 'E03', type: 'Flujo' },
  { id: 'R03', from: 'E03', to: 'E06', type: 'Información', bidirectional: true },
];

test('keeps canonical node names and separates labels of opposite and parallel links', () => {
  const { nodes, edges, width, height } = graphLayout([patient, desk, records], links, {});
  expect(nodes.get(patient.id).lines.join(' ')).toBe(patient.label);
  expect(nodes.get(records.id).lines.join(' ')).toBe(records.label);
  expect(nodes.get(desk.id).lines.join(' ')).toBe(desk.label);
  expect(edges[0].path).not.toEqual(edges[1].path);
  for (const edge of edges) {
    for (const node of nodes.values()) {
      const label = edge.labelBox;
      expect(
        Math.abs(node.x - label.x) >= (node.width + label.width) / 2 ||
          Math.abs(node.y - label.y) >= (node.height + label.height) / 2,
      ).toBe(true);
    }
    expect(edge.labelBox.x + edge.labelBox.width / 2).toBeLessThan(width);
    expect(edge.labelBox.y + edge.labelBox.height / 2).toBeLessThan(height);
  }
  expect(wrapGraphLabel('CoordinaciónInterdepartamental'.repeat(3)).join('')).toBe(
    'CoordinaciónInterdepartamental'.repeat(3),
  );
});

test('holds shared positions in current and desired projections, preserving display overrides', () => {
  const universe = [patient, desk, records, proposal];
  const options = {
    universe,
    universeLinks: links,
    typeOrder: [['actor'], ['resource'], ['flow']],
  };
  const display = { E03: { x: 840, y: 120 } };
  const current = graphLayout([patient, desk, records], links, display, options);
  const desired = graphLayout(universe, links, display, options);
  for (const [id, point] of current.nodes) {
    expect(desired.nodes.get(id).x).toBe(point.x);
    expect(desired.nodes.get(id).y).toBe(point.y);
  }
  expect(current.nodes.get('E03')).toMatchObject({ x: 840, y: 120 });
  expect(display).toEqual({ E03: { x: 840, y: 120 } });
});

test('uses finite routing for a state loop and visible bounds for an isolated state', () => {
  const state = { id: 'S0', type: 'state' };
  const isolated = { id: 'S1', type: 'state' };
  const output = graphLayout([state, isolated], [{ from: 'S0', to: 'S0', type: 't0' }], {});
  expect(output.nodes.get('S0').radius).toBeGreaterThan(0);
  expect(output.nodes.get('S1').y).not.toBe(output.nodes.get('S0').y);
  expect(output.edges[0].path).toMatch(/^M[\d.,-]+ C[\d., -]+$/u);
});
