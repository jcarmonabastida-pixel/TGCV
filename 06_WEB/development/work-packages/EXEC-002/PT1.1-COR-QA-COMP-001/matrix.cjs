const engines = ["chromium", "firefox", "webkit"];
const screens = [
  ["desktop", 1440, 900],
  ["tablet", 768, 1024],
  ["mobile", 390, 844],
];
const routes = [
  ["ES", "/", "es"],
  ["EN", "/en/", "en"],
  ["SL", "/404.html", "en"],
];
const rows = [];
for (const engine of engines)
  for (const [site, url, lang] of routes)
    for (const theme of ["light", "dark"]) {
      const add = (kind, device, width, height) =>
        rows.push({
          id: [engine, site, theme, kind, device].join("-"),
          engine,
          site,
          url,
          lang,
          theme,
          kind,
          device,
          width,
          height,
        });
      for (const [device, w, h] of screens) {
        add("core", device, w, h);
        add("reflow", device, w / 2, h / 2);
      }
      for (const w of [320, 384, 385, 480, 481, 1024, 1025])
        add("edge", String(w), w, 844);
    }
module.exports = { engines, rows };
if (require.main === module)
  console.log(
    [Object.keys(rows[0]), ...rows.map(Object.values)]
      .map((x) => x.join(","))
      .join("\n"),
  );
