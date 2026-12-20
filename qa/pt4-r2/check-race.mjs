import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createCoordinator } from "../../web/src/lib/demonstrator/coordinator.mjs";
import {
  displaysResult,
  resultContext,
} from "../../web/src/lib/demonstrator/result-context.mjs";
import { createStore, newCase } from "../../web/src/lib/demonstrator/store.mjs";

const model = JSON.parse(
  readFileSync(
    new URL(
      "../../web/src/lib/demonstrator/fixtures/diamond-reference.json",
      import.meta.url,
    ),
  ),
);

const evidence = [];
for (const change of ["model", "mapping", "scenario"]) {
  let saved;
  const persistence = {
    load: async () => saved,
    save: async (snapshot) => {
      saved = structuredClone(snapshot);
      return snapshot.token;
    },
  };
  const store = createStore(persistence);
  const coordinator = createCoordinator(store);
  await store.addCase(
    newCase({ name: "Diamond", model, id: "Diamond", nature: "calculation" }),
  );
  if (change === "mapping") {
    const { output: proposal } = await coordinator.execute("FCAPI03", {
      catalogue: {
        schema: "tgcv-target-catalogue-001",
        version: "r2-qa",
        transformations: [
          { id: "proposed-ab", source_state: "A", target_state: "B" },
        ],
      },
    });
    const candidateId = proposal.candidates[0].candidate_id;
    await coordinator.execute("FCAPI04", {
      id: candidateId,
      decision: "ACCEPTED",
      chosenCandidateId: candidateId,
    });
    assert.equal(store.state().effectiveMappings.length, 0);
  }
  const inputScenario = change === "scenario" ? "block_ac" : "baseline";
  store.navigate({ scenario: inputScenario });
  const start = store.state();
  const context = resultContext(start, "FCAPI08", inputScenario);
  let release;
  const barrier = new Promise((resolve) => {
    release = resolve;
  });
  const original = globalThis.crypto.subtle.digest.bind(
    globalThis.crypto.subtle,
  );
  let intercepted = false;
  globalThis.crypto.subtle.digest = async (...args) => {
    if (!intercepted) {
      intercepted = true;
      await barrier;
    }
    return original(...args);
  };
  try {
    const pending = coordinator.execute("FCAPI08");
    let currentScenario = inputScenario;
    if (change === "model") {
      await store.command("model", { model: { ...model, initial_state: "B" } });
    } else if (change === "mapping") {
      await coordinator.execute("FCAPI05");
      assert.equal(store.state().effectiveMappings.length, 1);
    } else {
      currentScenario = "r2-trial";
      await coordinator.execute("FCAPI06", {
        id: currentScenario,
        changes: { disabled_transitions: [] },
      });
      store.navigate({ scenario: currentScenario });
    }
    release();
    const result = await pending;
    assert.equal(result.revision, start.revision);
    assert(result.revision < store.state().revision);
    assert(
      !displaysResult({ context, result }, store.state(), currentScenario),
    );
    const reopened = createStore(persistence);
    await reopened.load();
    assert.equal(reopened.state().id, start.id);
    assert(
      !displaysResult({ context, result }, reopened.state(), currentScenario),
    );
    if (change === "scenario")
      assert(
        displaysResult({ context, result }, reopened.state(), inputScenario),
      );
    assert(
      reopened
        .current()
        .snapshot.records.some((entry) => entry.revision === start.revision),
    );
    evidence.push({
      change,
      initialRevision: start.revision,
      revision: reopened.state().revision,
      staleRejected: true,
      historicRevisionPersisted: true,
    });
  } finally {
    release();
    globalThis.crypto.subtle.digest = original;
  }
}
console.log(JSON.stringify(evidence, null, 2));
