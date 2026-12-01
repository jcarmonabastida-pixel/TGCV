import { defineConfig } from "astro/config";
import starlight from "@astrojs/starlight";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

export default defineConfig({
  srcDir: "./src",
  outDir: "./dist",
  markdown: {
    remarkPlugins: [remarkMath],
    rehypePlugins: [rehypeKatex]
  },
  integrations: [
    starlight({
      title: "Transformational Value — Chapters 1–3 PoC",
      customCss: ["./src/styles/katex.css"],
      tableOfContents: false,
      components: {
        Sidebar: "./src/components/ChapterIndexSidebar.astro"
      },
      defaultLocale: "es",
      locales: {
        es: { label: "Español", lang: "es" },
        en: { label: "English", lang: "en" }
      }
    })
  ]
});
