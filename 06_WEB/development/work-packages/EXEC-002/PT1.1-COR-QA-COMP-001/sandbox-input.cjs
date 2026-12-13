// Comprobación de solo lectura. No instala ni inicia el navegador.
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const assert = require("node:assert/strict");
const web = fs.realpathSync(path.resolve(__dirname, "../web"));
assert.equal(fs.realpathSync("."), web, "Se requiere la exportación web como cwd");
const repo = fs.realpathSync(process.argv[2]);
const script = path.join(repo, ".github/scripts/tgcv-chromium-sandbox.sh");
assert.equal(
  execFileSync("git", ["-C", repo, "hash-object", "--no-filters", script], {
    encoding: "utf8",
  }).trim(),
  "8f8e443048db008cd23f3f713d5598bd865b119c",
  "Script de sandbox distinto del candidato"
);
const file = fs.realpathSync("node_modules/playwright-core/browsers.json");
assert.equal(file, path.join(web, "node_modules/playwright-core/browsers.json"));
const shell = JSON.parse(fs.readFileSync(file, "utf8")).browsers.find(
  (browser) => browser.name === "chromium-headless-shell"
);
assert.equal(shell?.revision, "1255");
assert.equal(shell?.browserVersion, "159.0.8154.6");
console.log("Entrada Chromium verificada", shell.revision, shell.browserVersion);
