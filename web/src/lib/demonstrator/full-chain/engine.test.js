import { describe, expect, it } from 'vitest';
import temporal from '../fixtures/temporal.json';
import diamond from '../fixtures/diamond-reference.json';
import browser1 from '../fixtures/browser-v001.json';
import browser2 from '../fixtures/browser-v002.json';
import profile1 from '../fixtures/profile-1-baseline.json';
import profile2 from '../fixtures/profile-2-reference.json';
import { runModel } from './engine.mjs';
import { exportRunPackage, importRunPackage } from './packages.mjs';
import {
  applyCorrespondences,
  compareScenarios,
  deriveCorrespondences,
  executeSequence,
  evaluateConditions,
  explore,
  normalizeModel,
  rankTgcvCandidates,
  reviewCorrespondence,
} from './operations.mjs';

const expected = {
  baseline: ['S0', 'S1', 'S2', 'S3'],
  false_T1: ['S0', 'S2'],
  unknown_T1: ['S0', 'S2'],
  disable_T2: ['S0', 'S1', 'S2', 'S3'],
};
const traces = [
  ['O01', 'baseline', ['T1', 'T2'], 'COMPLETED', 'S3', 2, null],
  ['O02', 'baseline', ['T3', 'T4'], 'BLOCKED', 'S2', 1, 'temporal_prerequisite_not_satisfied'],
  ['O03', 'baseline', ['T1', 'T5', 'T3', 'T4'], 'COMPLETED', 'S3', 4, null],
  ['O04', 'false_T1', ['T1'], 'BLOCKED', 'S0', 0, 'condition_not_true'],
  ['O05', 'unknown_T1', ['T1'], 'BLOCKED', 'S0', 0, 'condition_not_true'],
  ['O06', 'disable_T2', ['T1', 'T2'], 'BLOCKED', 'S1', 1, 'transition_disabled_by_scenario'],
  ['O07', 'disable_T2', ['T1', 'T5', 'T3', 'T4'], 'COMPLETED', 'S3', 4, null],
];
const preset = { ...diamond, model_id: 'toy-diamond-001' };

describe('Independent temporal oracle', () => {
  it.each(traces)('%s · Q08/Q29', async (id, scenario, sequence, status, state, steps, reason) => {
    const trace = await executeSequence(temporal, scenario, sequence);
    expect([
      trace.status,
      trace.final_state,
      trace.steps.length,
      trace.blocked_step?.reason ?? null,
    ]).toEqual([status, state, steps, reason]);
    if (id === 'O02') expect(trace.blocked_step.required_transition_id).toBe('T1');
  });
  it.each([4, 1])('Q06/Q07 · depth %s retains exhaustive reachability', (max_depth) => {
    const result = runModel({ ...temporal, exploration: { ...temporal.exploration, max_depth } });
    for (const [id, states] of Object.entries(expected)) {
      expect(result.scenario_results[id].reachable_states).toEqual(states);
    }
    expect(result.scenario_results.baseline.truncated).toBe(true);
    expect(
      result.scenario_results.baseline.trajectories.every((path) => path.length <= max_depth + 1),
    ).toBe(true);
  });
  it('Q01/Q03 · imported data remains immutable and conditions distinguish three values', () => {
    const saved = JSON.stringify(temporal);
    expect(() => normalizeModel({ ...temporal, initial_state: '?' })).toThrow();
    expect(
      ['baseline', 'false_T1', 'unknown_T1'].map(
        (id) => evaluateConditions(temporal, id).find((row) => row.transition_id === 'T1').status,
      ),
    ).toEqual(['TRUE', 'FALSE', 'UNKNOWN']);
    expect(JSON.stringify(temporal)).toBe(saved);
  });
  it('Q04 · reviewed mappings only apply against the same catalogue and model', async () => {
    const catalogue = {
      schema: 'tgcv-target-catalogue-001',
      version: 'fixture-1',
      transformations: [{ id: 'tau1', source_state: 'S0', target_state: 'S1' }],
    };
    const proposal = await deriveCorrespondences(temporal, catalogue);
    const id = proposal.candidates[0].candidate_id;
    const rejected = reviewCorrespondence(proposal, id, 'REJECTED');
    expect((await applyCorrespondences(temporal, catalogue, rejected)).mappings).toEqual([]);
    const accepted = reviewCorrespondence(proposal, id, 'ACCEPTED');
    const first = await applyCorrespondences(temporal, catalogue, accepted);
    expect(first.mappings[0].tgcv_transformation_id).toBe('tau1');
    expect(
      (await applyCorrespondences(temporal, catalogue, accepted, first.mappings)).mappings,
    ).toEqual(first.mappings);
    await expect(
      applyCorrespondences(temporal, { ...catalogue, version: 'other' }, accepted),
    ).rejects.toThrow();
  });
  it('Q05/Q06 · compares operational accessibility and reachable states independently', async () => {
    const result = await compareScenarios(preset, 'baseline', 'block_ac');
    expect(result.reachability.removed).toEqual(['C']);
    expect(result.accessibility.removed).toEqual(['tau_t_ac', 'tau_t_cd']);
  });
  it('Q09 · ranking keeps ties, honors restrictions and is reproducible', async () => {
    const { snapshot } = await explore(preset, 'baseline');
    const config = {
      contract_version: 'tgcv-heuristic-config-001',
      criteria: [{ id: 'size', type: 'minimize_steps' }],
      constraints: [],
    };
    const ranked = await rankTgcvCandidates(snapshot, config);
    expect(ranked.ties[0].candidate_ids).toHaveLength(2);
    expect(await rankTgcvCandidates(snapshot, config)).toEqual(ranked);
    const restricted = await rankTgcvCandidates(snapshot, {
      ...config,
      constraints: [
        { id: 'only-left', type: 'require_transformation', transformation_id: 'tau_t_ab' },
      ],
    });
    expect(restricted.ranked_candidate_ids).toHaveLength(1);
    expect(restricted.results.some((item) => item.eligibility === 'INELIGIBLE')).toBe(true);
  });
  it('Q22–Q24 · replay candidate package and reject outcome for a blocked trace', async () => {
    const trace = await executeSequence(temporal, 'baseline', ['T3', 'T4']);
    const pkg = await exportRunPackage(temporal, 'baseline', { trace });
    expect((await importRunPackage(pkg)).status).toBe('REPLAY_VERIFIED');
    await expect(
      exportRunPackage(temporal, 'baseline', {
        trace,
        outcome: { execution_id: trace.execution_id },
      }),
    ).rejects.toThrow('OUTCOME_LINK_INVALID');
    await expect(importRunPackage({ ...pkg, scenario_id: 'false_T1' })).rejects.toThrow(
      'PACKAGE_INTEGRITY',
    );
  });
  it.each([profile1, profile2])('Q24 · replay archived $input.rule_profile.type', async (pkg) => {
    const result = await importRunPackage(pkg);
    expect(result.status).toBe('REPLAY_VERIFIED');
    expect(() => normalizeModel(pkg.input)).toThrow(/Perfil/);
  });
});

it('Q07 · amount and depth limits do not conflate reachable states with enumeration', async () => {
  const model = { ...preset, exploration: { max_depth: 1, max_trajectories: 1 } };
  const result = await explore(model, 'baseline');
  expect(result.scenario.reachable_states).toEqual(['A', 'B', 'C', 'D']);
  expect(result.scenario.trajectories).toHaveLength(1);
  expect(result.scenario.truncated).toBe(true);
  expect(result.trajectories.truncated).toBe(true);
  expect(result.trajectories.paths).toHaveLength(1);
});

it('Q09 · inverted preferences change the preferred candidate', async () => {
  const { snapshot } = await explore(preset, 'baseline');
  const rank = async (type) =>
    rankTgcvCandidates(snapshot, {
      contract_version: 'tgcv-heuristic-config-001',
      constraints: [],
      criteria: [{ id: 'P1', type, transformation_id: 'tau_t_ab' }],
    });
  const a = await rank('prefer_transformation');
  const b = await rank('avoid_transformation');
  expect(a.ranked_candidate_ids).toEqual([...b.ranked_candidate_ids].reverse());
});

it.each([browser1, browser2])('Q24 · archived browser $package_version', async (pkg) => {
  expect((await importRunPackage(pkg)).status).toBe('REPLAY_VERIFIED');
  expect((await importRunPackage(pkg)).reference).toBe('d717c36831c7a203ec7cdc15c79bc23351f36e63');
});
