# TGCV Web — Development agent instructions

These instructions extend the repository-level `AGENTS.md`. The current authorized work package and the canonical web documentation determine each task's scope; this file does not grant permission to execute a package or publish a change.

## Concurrent planning

For TGCV Web only, permanent Work coordination requires demonstrated bidirectional automatic Codex Cloud communication and net operational benefit. Human handoff is a contingency; if manual-only, use direct Direction–Codex coordination and Work for occasional planning. Do not block authorized development on the pilot. Execute complete authorized packages autonomously, consolidate returns, avoid duplicate reviews and escalate only material scope, architecture, risk, permission or acceptance decisions. The authorized read-only Initial Prompt precedes the three initial packages; its accepted result is shared via GitHub, with per-session preflight. Never infer Git, Actions, spending or publication permissions. Record actual coordination time, handoffs, waits and limitations; do not fabricate automation or concurrency.

For TGCV Web only, follow the Master Plan's dependency-driven schedule: after F0 acceptance and package-specific authorization, F1, F3 and F4 stage 1 may proceed concurrently. F2 starts when the required Starlight infrastructure is available, without waiting for F1 closure. F4 stage 2 requires accepted Part I integration in Starlight. Coordinate shared interfaces and branch changes; verify integrated regressions before F5. Planning does not grant execution or publication permission.

For TGCV Web, D01–D06 established human handoff as an initial contingency. Follow [Work Workflow](../06_WEB/development/TGCV_WEB_WORK_WORKFLOW.md) and the [shared Work–Codex contract](../06_WEB/development/technical/TGCV_WEB_WORK_CODEX_CONTRACT.md). Automated dispatch, persistent scheduling and independent Codex session concurrency are not accredited. Verify ficha revision/hash, session receipt, authorization, exact base, accepted predecessors and exclusive ownership. A receipt is not acceptance; return the structured result with attempt, evidence and remaining effort. Stop affected consumers on interface or base divergence; preserve independent authorized work. GitHub remains authoritative. Respect package ownership and do not write concurrently to another package's assigned files or deliverables. Protect LB0 once established by PT0-TRANS-07: do not overwrite backup artifacts or restore/change repository references without explicit authorization.

## Platform and operating model

Build **one Astro application** in `web/`, with Starlight for detailed content. Reuse shared components, styles, identity, routes, and language handling across SP1–SP4. Do not introduce a second production website or install a full replacement template over the existing Home.

Codex Cloud performs engineering, technical validation, and scoped corrections. GitHub preserves versioned sources. GitHub Actions performs authorized browser E2E, responsive, and accessibility checks. A human reviews reports and sends actionable defects back to Codex. The autonomous correction circuit is frozen; it does not block F1 and must not be reactivated.

## Visual identity and experience

Preserve the approved Home and TGCV design: TG `#176B78`, CV `#9C542F`, background `#F7F7F4`, surface `#E9ECE9`, IBM Plex Sans, wordmark, descriptor, navigation, and responsive components. Check the current Home masters before altering copy, hierarchy, or layout.

The primary navigation is **Explora / Investiga / Aprende / Experimenta / Conecta**. Preserve the approved Home section order and Hero calls to action. Elsewhere prefer meaningful links, clear hierarchy, and accessible interactions to decorative or unnecessary complexity.

Support natural, equivalent Spanish and English, with correct language metadata, matching routes, and an accessible language switcher. Do not display unavailable navigation or future functionality as implemented.

## Editorial and scientific integrity

TRANSFORMATIONAL VALUE is an independent editorial project. Its canonical source is on `strategy/transformational-value-learning`. The web imports approved chapters, translations, figures, references, and glossary items into Starlight; it does not edit the book or merge its entire branch. The current base for integration is **Part I, chapters 1–6 ES/EN**, with its approved associated resources.

SP2 owns technical integration and reproducible one-way synchronization; editorial approval stays with the book project. Check the historical Starlight PoC for reusable preparation methods before designing a new pipeline. Preserve meaning, references, math, and diagrams.

Scientific pages and evidence dossiers follow the current matrix and original sources. Distinguish synthetic evidence, empirical validation, educational illustration, and software behavior. Never fabricate results or public artifact URLs. Use stable evidence IDs and separate ES/EN fichas linked to authorized originals.

## Interactive experiences

The Home Playground should explain an intervention and changes in accessible transformations without invented model output. The Integrated TGCV Demonstrator combines TGCV Full Chain with the VALUE methodological journey in one interface with coherent state and traceability. **Value Explorer has no pre-existing implementation** to audit; design that capability within the integrated demonstrator.

Learning explorers are tied to the book's canonical specifications and objectives. SP2 owns editorial meaning; SP4 owns implementation. Keep editorial, logic, presentation, and integration layers separate; use one calculation model for both languages. The [technical contract](../06_WEB/development/technical/TGCV_WEB_LEARNING_EXPLORERS_CONTRACT.md) contains the functional cases, dependencies, and gaps. Do not implement unapproved interactive resources.

## Engineering, dependencies and validation

Work from the authorized branch and cleanly identified SHA. Before execution, verify package ID, authorization, predecessor deliverables, base SHA, assigned branch, exclusive file/component scope, shared interfaces, expected outputs, tests and integration conditions against the approved plan. If ownership overlaps or a prerequisite is missing, stop the affected work and coordinate; independent authorized work may continue. Report actual human effort where known, agent elapsed time, calendar duration, costs where available, deviations and remaining effort separately; do not invent measurements. Inspect existing code and reuse its components before adding dependencies or frameworks. Use npm and the versioned lockfile; obtain authorization for new dependencies, version upgrades, and consequential architecture changes. Never silently run automatic dependency fixes.

From `web/`, `npm run validate` checks types, lint, formatting, unit tests and build. It does **not** run browser E2E or accessibility. Prepare and maintain Playwright E2E and axe-core tests in their designated suites; run browser checks through the approved Actions contract only when authorized.

Use the three engines and desktop/tablet/mobile scope defined in the [browser contract](../06_WEB/development/technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md). Do not weaken Chromium sandbox or global protections, bypass failures, remove tests, or mark missing tests as passing. Target WCAG 2.2 AA with keyboard, focus, semantic labels, sufficient contrast, sensible motion, and accessible text alternatives. Automated checks alone are not a certification. PT1.1 must resolve the selector-of-language `aria-prohibited-attr` incomplete/serious observation, review semantics and revalidate across all three engines and viewport sizes before package acceptance.

Chrome managed from Codex Cloud may support quick fixture inspection but is **not** an equivalent replacement for the Playwright runner. Report PASS, FAIL, BLOCKED, and NOT RUN accurately, with candidate SHA and run references.

## Git, evidence and publication

Before any authorized push, verify public-content classification, branch, base, diff, applicable workflow triggers, permissions, and cost. Follow the [administrative continuity protocol](../06_WEB/development/technical/TGCV_WEB_GIT_CONTINUITY_PROTOCOL.md) when read-only administrator APIs are inaccessible. Inspect remote identity and available Actions activity after a push. Stop for unexpected runs, a real security failure, or a denied write; never bypass controls.

TGCV-Exchange is only an authorized temporary private exchange; TGCV-Evidence is the approved private custody destination. Verify file identity, provenance, SHA-256 when appropriate, permissions, and destination. Do not treat temporary artifact links as permanent public evidence. Public deployment, organizational transfer, and publishing are separate decisions.

## Package closure

Review the complete diff; run authorized checks; document sources, results, exclusions, and unresolved limitations; and update affected masters in natural, integrated prose. Keep administrative histories in their registers rather than inserting large decision paragraphs into the Master Plan or Workflow. Verify the remote content after authorized consolidation.

A package closes only after the applicable technical, editorial, scientific, functional, visual, and strategic acceptance. PT0 and F0 are closed; F1 is not automatically authorized.
