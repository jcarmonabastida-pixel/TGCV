import { readFileSync } from 'node:fs';
import { createCoordinator } from '../../web/src/lib/demonstrator/coordinator.mjs';
import { createStore, newCase } from '../../web/src/lib/demonstrator/store.mjs';

const model = JSON.parse(readFileSync(new URL('../../web/src/lib/demonstrator/fixtures/diamond-reference.json', import.meta.url)));
const store = createStore({ save: async (snapshot) => snapshot.token });
await store.addCase(newCase({ name:'Diamond', model, id:'Diamond', nature:'calculation' }));
let release;
const barrier = new Promise((resolve) => { release = resolve; });
const original = globalThis.crypto.subtle.digest.bind(globalThis.crypto.subtle);
let intercept = true;
globalThis.crypto.subtle.digest = async (...args) => {
  if (intercept) {
    intercept = false;
    await barrier;
  }
  return original(...args);
};
try {
  const operation = createCoordinator(store).execute('FCAPI08');
  await store.command('model', { model:{...model, initial_state:'B'} });
  release();
  const result = await operation;
  const current = store.current();
  const previousPresentationWouldDisplay = result.caseId === current.state.id &&
    result.scenarioId === current.interaction.scenario && result.status !== 'NOT_RUN';
  const exposesStaleResult = previousPresentationWouldDisplay && result.revision !== current.state.revision;
  console.log(JSON.stringify({ operation:result.operationId, resultRevision:result.revision,
    visibleRevision:current.state.revision, previousPresentationWouldDisplay, exposesStaleResult }));
  if (!exposesStaleResult) throw new Error('No se reprodujo el riesgo de presentación basal');
} finally {
  globalThis.crypto.subtle.digest = original;
}
