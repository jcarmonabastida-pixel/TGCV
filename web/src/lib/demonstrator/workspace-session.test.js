import { describe, expect, it } from 'vitest';
import { restorableInteraction, workspaceSession } from './workspace-session.mjs';

describe('Demonstrator tab session', () => {
  const interaction = { mode: 'free', depth: 'expanded', instrument: 5, scenario: 'working' };

  it('reads legacy preferences and isolates cases, cycles and languages', () => {
    const values = new Map([
      ['tgcv-integrated-interaction', JSON.stringify({ caseId: 'old', interaction })],
    ]);
    const storage = () => ({
      getItem: (key) => values.get(key),
      setItem: (key, value) => values.set(key, value),
    });
    const first = workspaceSession(storage);
    expect(first.interaction('old')).toEqual(interaction);
    const a8 = { cycle: 'cycle-1', code: 'A8', locale: 'es' };
    const draft = { text: 'Aprendizaje pendiente', status: 'DRAFT', revision: 1 };
    first.saveDraft('old', a8, draft);
    first.saveInteraction('other', { ...interaction, instrument: 2 });
    const restored = workspaceSession(storage);
    expect(restored.draft('old', a8)).toEqual(draft);
    expect(restored.draft('other', a8)).toBeUndefined();
    expect(restored.draft('old', { ...a8, cycle: 'cycle-2' })).toBeUndefined();
    expect(restored.draft('old', { ...a8, locale: 'en' })).toBeUndefined();
    expect(restored.interaction('other').instrument).toBe(2);
    restored.saveDraft('old', a8, null);
    expect(workspaceSession(storage).draft('old', a8)).toBeUndefined();
    expect(JSON.parse(values.get('tgcv-integrated-interaction')).caseId).toBe('old');
  });

  it('keeps in-memory drafts if storage fails and drops stale scenario references', () => {
    const offline = workspaceSession(() => {
      throw new Error('disabled');
    });
    offline.saveInteraction('case', interaction);
    const context = { id: 'case', model: { scenarios: [{ id: 'baseline' }] } };
    expect(restorableInteraction(context, offline.interaction('case'))).toMatchObject({
      instrument: 5,
      mode: 'free',
      scenario: 'baseline',
      referenceCase: null,
    });
  });
});
