import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const fromWeb = createRequire(
  new URL("../../web/package.json", import.meta.url),
);
const { createServer } = await import(fromWeb.resolve("vite"));
const { parseFragment } = await import(fromWeb.resolve("parse5"));
const server = await createServer({
  configFile: false,
  root: fileURLToPath(new URL("../../web", import.meta.url)),
  server: { middlewareMode: true, hmr: false },
});
const depthLevels = ["essential", "expanded", "detail"];
const recommendations = [
  [0, 3, 5],
  [0, 1, 2, 3],
  [0, 1, 2, 3],
  [0, 1, 2, 3, 4, 5],
  [3, 0, 1, 2, 4, 5],
  [4, 0, 1, 2, 3, 5],
  [5, 3, 0, 1, 2, 4],
];

function nodes(node) {
  return [node, ...(node.childNodes ?? []).flatMap(nodes)];
}

function attr(node, name) {
  return node.attrs?.find((item) => item.name === name)?.value;
}

try {
  const modules = await Promise.all(
    ["presentation.mjs", "fixtures/cases.mjs", "store.mjs"].map((file) =>
      server.ssrLoadModule("/src/lib/demonstrator/" + file),
    ),
  );
  const [{ presenter }, { caseTemplate }, { createStore, newCase }] = modules;
  const { createCoordinator } = await server.ssrLoadModule(
    "/src/lib/demonstrator/coordinator.mjs",
  );
  const reports = [];
  for (const kind of ["diamond", "clinic", "own"]) {
    const store = createStore();
    await store.addCase(newCase(caseTemplate(kind, "es", "Case under review")));
    const original = store.state();
    let renders = 0;
    for (const mode of ["guided", "free"])
      for (const depth of depthLevels) {
        for (let phase = 0; phase < 7; phase++)
          for (let instrument = 0; instrument < 6; instrument++) {
            store.navigate({ mode, depth, phase, instrument });
            const context = store.current();
            const rendersByLanguage = [];
            for (const language of ["es", "en"]) {
              const ui = { results: {}, wide: true, narrow: false };
              const markup = presenter(language).render(context, ui);
              assert(
                !markup.includes("[object Object]"),
                "Unlocalised data rendered for " + kind,
              );
              const parts = nodes(parseFragment(markup));
              const work = parts.find(
                (node) => attr(node, "data-region") === "work",
              );
              assert(work);
              const toolIds = nodes(
                parts.find(
                  (node) => attr(node, "data-region") === "instruments",
                ),
              )
                .filter((node) => attr(node, "data-action") === "instrument")
                .map((node) => +attr(node, "data-index"));
              assert.deepEqual(toolIds, [0, 1, 2, 3, 4, 5]);
              if (mode === "guided") {
                const journey = parts.find(
                  (node) => attr(node, "data-region") === "value",
                );
                const suggestions = nodes(journey)
                  .filter((node) => attr(node, "data-action") === "instrument")
                  .map((node) => +attr(node, "data-index"));
                const expected =
                  depth === "essential"
                    ? recommendations[phase].slice(0, 1)
                    : recommendations[phase];
                assert.deepEqual(suggestions, expected);
              } else {
                assert(
                  !parts.some((node) => attr(node, "data-region") === "value"),
                );
              }
              rendersByLanguage.push(
                nodes(work).flatMap((node) => {
                  const action =
                    attr(node, "data-action") ?? attr(node, "data-command");
                  return action ? [action] : [];
                }),
              );
              renders++;
            }
            assert.deepEqual(rendersByLanguage[0], rendersByLanguage[1]);
          }
      }
    assert.equal(
      store.state(),
      original,
      "Navigation must preserve the authoritative case",
    );
    reports.push({
      fixture: kind,
      renders,
      languageActionParity: true,
      valueOrientation: true,
      caseIdentity: true,
    });
  }
  const mutationProof = [];
  for (const kind of ["diamond", "clinic", "own"]) {
    const store = createStore();
    const coordinator = createCoordinator(store);
    const source = caseTemplate(kind, "es", "Case under review");
    const before = JSON.stringify(source);
    const first = newCase(source);
    const second = newCase(source);
    assert.notEqual(first.id, second.id);
    await store.addCase(first);
    await store.addCase(second);
    await store.activate(first.id);
    if (kind === "diamond") {
      await coordinator.execute("FCAPI06", {
        id: "copy-only",
        parentId: "baseline",
        changes: { disabled_transitions: ["t_ac"] },
      });
      assert(
        store
          .state()
          .model.scenarios.some((scenario) => scenario.id === "copy-only"),
      );
    } else if (kind === "clinic") {
      const updated = structuredClone(store.state().vsm);
      updated.elements[0].label = "Persona solicitante";
      await coordinator.execute("VAPI03", updated);
      assert.equal(store.state().vsm.elements[0].label, "Persona solicitante");
    } else {
      const proposed = structuredClone(store.state().model);
      proposed.states.push("S1");
      proposed.transitions.push({ id: "t_new", source: "S0", target: "S1" });
      const validated = await coordinator.execute("FCAPI02", {
        model: proposed,
      });
      await store.command("model", { model: validated.output });
      assert.deepEqual(store.state().model.states, ["S0", "S1"]);
    }
    const pack = await coordinator.exportCase();
    const recovered = createStore();
    const recovery = createCoordinator(recovered);
    await recovery.confirmImport(await recovery.inspectImport(pack));
    assert.deepEqual(recovered.state(), store.state());
    const corrupt = structuredClone(pack);
    corrupt.case.name = "Altered without updating fingerprint";
    await assert.rejects(
      () => recovery.inspectImport(corrupt),
      /CASE_PACKAGE_INTEGRITY/,
    );
    assert.deepEqual(recovered.state(), store.state());
    await recovered.command("editArtifact", {
      code: "A1",
      patch: { text: "Continued after recovery" },
    });
    const continued = await recovery.exportCase();
    assert.equal(continued.manifest.caseId, pack.manifest.caseId);
    assert.equal(continued.manifest.revision, pack.manifest.revision + 1);
    assert.equal(
      (await recovery.inspectImport(continued)).evidence.sha256,
      continued.sha256,
    );
    await store.activate(second.id);
    assert.deepEqual(store.state(), second);
    assert.equal(JSON.stringify(source), before);
    mutationProof.push({
      fixture: kind,
      editOnlyOnFirstCopy: true,
      sourcePreserved: true,
      recoveryExact: true,
      recoveredCaseContinues: true,
      rejectedCorruptPackage: true,
    });
  }
  console.log(JSON.stringify({ cases: reports, mutationProof }, null, 2));
} finally {
  await server.close();
}
