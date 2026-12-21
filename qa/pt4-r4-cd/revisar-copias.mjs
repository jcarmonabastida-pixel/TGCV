// Exercise original and two working copies using the actual fixture and coordinator.
import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const fromWeb = createRequire(new URL("../../web/package.json", import.meta.url));
const { createServer } = await import(fromWeb.resolve("vite"));
const server = await createServer({
  configFile: false,
  root: fileURLToPath(new URL("../../web", import.meta.url)),
  server: { middlewareMode: true, hmr: false },
});
const load = (name) => server.ssrLoadModule("/src/lib/demonstrator/" + name);
try {
  const [{ createCoordinator }, { createStore, newCase }, { caseTemplate }, { presenter }] =
    await Promise.all(["coordinator.mjs", "store.mjs", "fixtures/cases.mjs", "presentation.mjs"].map(load));
  const results = [];
  for (const kind of ["diamond", "clinic", "own"]) {
    const source = caseTemplate(kind, "es", "Caso propio de prueba");
    const sourceBefore = structuredClone(source);
    const store = createStore();
    const coordinator = createCoordinator(store);
    const copies = [newCase(source), newCase(source)];
    assert.notEqual(copies[0].id, copies[1].id);
    for (const copy of copies) await store.addCase(copy);
    await store.activate(copies[0].id);
    if (kind === "diamond") {
      const result = await coordinator.execute("FCAPI06", {
        id: "copied-variant",
        parentId: "baseline",
        changes: { disabled_transitions: ["t_ac"] },
      });
      assert(result.output);
      assert(store.state().model.scenarios.some(({ id }) => id === "copied-variant"));
    } else if (kind === "clinic") {
      const vsm = structuredClone(store.state().vsm);
      vsm.elements[0].label = "Copia de prueba";
      assert((await coordinator.execute("VAPI03", vsm)).output);
      assert.equal(store.state().vsm.elements[0].label, "Copia de prueba");
      assert.equal(store.state().model, null);
    } else {
      const model = structuredClone(store.state().model);
      model.states.push("S1");
      model.transitions.push({ id: "qa-step", source: "S0", target: "S1" });
      const validated = await coordinator.execute("FCAPI02", { model });
      await store.command("model", { model: validated.output });
      assert.deepEqual(store.state().model.states, ["S0", "S1"]);
    }
    await store.activate(copies[1].id);
    assert.deepEqual(store.state(), copies[1]);
    assert.deepEqual(source, sourceBefore);
    let renders = 0;
    const original = store.state();
    const controls = (markup) => [...markup.matchAll(/data-(?:action|command)="([^"]+)"/g)].map((match) => match[1]);
    for (const phase of [0, 1, 2, 3, 4, 5, 6])
      for (const mode of ["guided", "free"])
        for (const depth of ["essential", "expanded", "detail"])
          for (const instrument of [0, 1, 2, 3, 4, 5]) {
            store.navigate({ phase, mode, depth, instrument });
            const ui = { results: {}, referenceId: "baseline", wide: true, narrow: false };
            const es = presenter("es").render(store.current(), ui);
            const en = presenter("en").render(store.current(), ui);
            assert(!es.includes("[object Object]") && !en.includes("[object Object]"));
            assert.deepEqual(controls(es), controls(en));
            renders += 2;
          }
    assert.equal(store.state(), original);
    results.push({ fixture: kind, independentCopies: true, sourcePreserved: true, languageActionParity: true, renders });
  }
  console.log(JSON.stringify({ node: process.version, results }, null, 2));
} finally {
  await server.close();
}
