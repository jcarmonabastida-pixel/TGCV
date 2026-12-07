# TGCV Web — Development Agent Instructions

## Current cloud-first operating rules for TGCV Web — DEC-PT0-CLOUD-001

These rules supersede earlier mandatory local execution, CLI profile and local network prescriptions for web work only. Historical controls remain evidence, not proof of cloud equivalence. WSL and CLI are optional auxiliary resources. During PT0 only explicitly authorized environment preparation is permitted; the Initial Prompt and Phase 1 development remain gated. Never expand EXEC-004.

Use the authorized work package as the unit of execution: ChatGPT prepares the specification; direction authorizes; GitHub supplies the consolidated base and dedicated branch; Codex Cloud implements and validates within scope; GitHub Actions provides authorized independent validation; ChatGPT and direction review; authorized Git consolidation and verified master updates close the package. Do not assume shared conversational context. Never develop on main. Separate implementation, commit/push/integration and publication approvals.

Verify effective remote isolation, read-only audit versus scoped development, least privilege and restricted network before real work. Instructions alone are not enforcement. Use private environment visibility, managed credentials without exposure, and verified private previews only. No automatic permission expansion, public previews or deployments. The repository is public; every push may expose content. Restricted material requires separately authorized remote storage. Local source paths are auxiliary inventory, not cloud access grants. Transfer only selected authorized verified copies; preserve originals and provenance. Do not create repositories or change visibility without approval.

For web work use the authorized checkout and integration reference strategy/tgcv-web-master; verify branch, status and upstream before operating, preserve unrelated changes and use a dedicated package branch for development. Do not create worktrees unless explicitly requested. Use Node 22.23.5 and npm 10.9.9, the existing lockfile and approved validation commands. Verify compatible browsers, server lifecycle, evidence recovery and private preview before acceptance. Missing accessibility tests are not a pass. Do not install or update project dependencies without authorization. No active processes at PT0 completion. See Technical Baseline and Codex Workflow for current gates.



## 1. Project scope

Develop the TGCV website as a single Astro project with a shared design system.

The website combines public-facing research communication, structured learning content, scientific evidence dossiers and interactive demonstrators.

Repository-level AGENTS.md instructions also apply.

## 2. Authoritative web documentation

Consult the current master documents under 06_WEB/:

- TGCV_WEB_MASTER_BRIEF_v0.1.md
- TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md
- TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md
- TGCV_WEB_HOME_EXPERIENCE_v0.1.md
- TGCV_WEB_HOME_COPY_v0.1.md

Follow approved decision locks and current editorial authority.

Historical documents are reference material, not automatic implementation instructions.

Consult the development plan and authorized source map before starting each work package. Use the current canonical scientific matrix from main in read-only mode as specified in the repository instructions. Consult the current master decision locks. Do not automatically transfer historical page content: recover, select, propose editorial content, obtain approval, design and implement.

## 3. Architecture

Maintain one Astro project.

- Use Astro components and shared layouts for primary website pages.
- Use Starlight for structured learning, scientific documentation and evidence dossiers.
- Share identity, design tokens and navigation conventions.
- Maintain coherent bilingual routing.
- Prefer static generation where appropriate.
- Introduce client-side interactivity only where required.
- Avoid unnecessary frameworks and architectural duplication.

Do not replace the existing project with a new template.

### Authorized local sources

The following is the target authorization matrix, not a grant of effective filesystem permissions. Use the local source configuration guide and authorized source map to locate specific assets; never synchronize entire historical repositories indiscriminately.

| Relative location | Audit | Development | Purpose |
|---|---|---|---|
| TGCV-web/ | Read | Read/write | Active web project |
| TGCV/ | Read | Read | Historical repository and research |
| Downloads/ | Selective read | Selective read | SP3/SP4 datasets, artifacts and distributions |
| RUST/dataset/ | Read | Read | SP3 Rust datasets |
| SWIM/ | Read | Read | SP3 simulation and source code |
| TGCV-CANVAS-EVAL/ | Read | Read | SP3/SP4 candidate evaluation |
| TGCV-FullChain-demo-20261019/ | Read | Read | Historical Full Chain |
| TGCV-learning-preview-20261201/ | Read | Read | SP2 learning preview |
| stratus-tgcv-trial/ | Optional read | Optional read | SP1/PT0.5 technical reference |
| SSH and GitHub credentials | Denied | Denied | Outside agent access |
| Other personal directories | Denied | Denied | Out of scope |

Initial profiles authorize only the web project, minimal system reads and NVM, not external sources. Add external sources selectively in read-only mode only after authorization and renewed isolation checks. Never write to historical repositories, datasets or canonical editorial sources. Stratus is an optional technical reference for Astro structure, Vitest, ESLint, validation, editorial configuration and documentation, not a normative source. Do not import its template, dependencies, design system, LICENSE or CONTRIBUTING.md automatically or treat them as TGCV governance.

## 4. Design system

Preserve the approved TGCV identity and existing Home implementation.

Use the shared design tokens and components.

Maintain:

- TG identity color: #176B78.
- CV identity color: #9C542F.
- IBM Plex Sans typography.
- Default background: #F7F7F4.
- Neutral surface: #E9ECE9.
- Primary text: #242B31.
- Secondary text: #59636B.
- Consistent spacing and typography scales.
- Responsive layouts and accessible interactions.

Preserve the approved wordmark and descriptor composition.

Do not introduce decorative elements, illustrations, icons or animations without an identified design purpose and consistency with approved master documents.

## 5. Navigation and user experience

Follow the approved primary navigation:

- Explora.
- Investiga.
- Aprende.
- Experimenta.
- Conecta.

Maintain the approved Home section order.

Preserve the approved two-button Hero call to action.

Use text links for other calls to action unless an approved design specifies otherwise.

Do not introduce carousels or unnecessary interaction complexity.

Ensure navigation works on desktop and mobile, including dropdown menus and keyboard interaction.

## 6. Bilingual content

Support Spanish and English.

- Use natural editorial language in each language.
- Avoid literal translations and unnecessary anglicisms.
- Write clearly and concisely, without unnecessarily academic language.
- Maintain equivalent meaning and scientific scope.
- Preserve terminology consistently.
- Maintain equivalent navigation and page relationships.
- Set appropriate language metadata.
- Complete and obtain acceptance of PT1.1.1 shared bilingual infrastructure, PT1.1.2 English Home and PT1.1.3 integrated ES/EN validation before starting PT1.2. Preserve the approved Spanish Home, reuse components and styles, reconcile English copy with current Home Experience, and verify both language routes, language switching, responsive layout, accessibility and absence of regressions. Implement and obtain acceptance of each subsequent page in both languages before starting the next. Do not invent unavailable destinations or treat local acceptance as publication authorization.

Do not expose internal research identifiers unnecessarily in public-facing content.

## 7. Scientific communication

Use canonical scientific sources and the current Evidence-to-Claim Matrix.

Distinguish scientific evidence from educational illustrations and software demonstrations.

Preserve limitations and uncertainty.

Do not imply external validation, standard adoption, universal applicability or causal prediction without supporting evidence.

## 8. Learning, Starlight and continuous editorial integration

### 8.1. Independent editorial project

TRANSFORMATIONAL VALUE remains an independent editorial project, coordinated with the TGCV web development project.

The editorial project is responsible for:

- Book architecture and conceptual development.
- Chapter writing, translation and editorial review.
- Scientific review and content approval.
- Development of figures, references and educational resources.

The web project is responsible for technical integration, presentation, navigation, accessibility and authorized publication.

### 8.2. Single canonical editorial source

The canonical source of the book is maintained in the strategy/transformational-value-learning branch.

Each chapter and associated editorial resource must have a single canonical editorial source.

Content integrated into the Astro website is a derived representation, not an independent editable editorial version.

Do not modify canonical book content from the web development branch.

If editorial corrections are required, report them to the editorial project and integrate the corrected version after approval.

### 8.3. Continuous editorial integration

SP2 includes the development and maintenance of a reproducible editorial integration mechanism.

The integration mechanism must:

- Identify new and updated editorial content.
- Verify its approval status before integration.
- Retrieve content from an explicit Git reference.
- Preserve source provenance and version traceability.
- Integrate approved chapters, translations, figures, glossaries, references and educational resources.
- Apply only necessary technical transformations.
- Update Starlight navigation, indexes and cross-references.
- Detect editorial changes and integration discrepancies.
- Generate a validation and integration report.

Review and reuse the existing learning preview PoC and content preparation mechanisms where appropriate.

Do not introduce a new synchronization architecture without evaluating existing capabilities.

### 8.4. Editorial integrity

Preserve reviewed and approved Transformational Value chapters.

Adapt presentation, navigation, references and technical formatting without unnecessary editorial changes.

Validate that technical transformations preserve the meaning, structure, scientific scope and integrity of the approved source material.

Do not automatically integrate unapproved drafts or overwrite canonical editorial sources.

### 8.5. Learning experience

Support:

- Progressive reading.
- Hierarchical and contextual navigation.
- Chapter indexes.
- Search.
- Glossary access.
- Bibliographic references.
- Cross-references.
- Mathematical notation.
- Diagrams and educational resources.
- Equivalent Spanish and English learning experiences.

Maintain the distinction between TGCV, Transformational Value, VALUE and the proposed software ecosystem.

Do not create a second independent production website for learning content.

### 8.6. Integration and publication controls

Editorial synchronization must be unidirectional, from the canonical editorial source to the web representation.

Do not merge entire editorial branches merely to retrieve approved content.

Validate each integration, generate a change report and request acceptance before consolidation into the web integration branch.

Content integration does not constitute authorization for public publication.

Maintain the ability to integrate future approved chapters and resources independently of the initial website development cycle.

## 9. Scientific evidence dossiers

Build evidence dossiers from the approved evidence matrix.

For each dossier:

- Identify the supported claim.
- Identify canonical protocols, manuscripts and decisions.
- Locate relevant datasets and artifacts.
- Verify provenance and integrity where possible.
- Preserve the scientific interpretation and limitations.
- Distinguish public assets from restricted or unverified assets.

Do not publish original datasets or provide download links without verified availability and authorization.

Apply DEC-SP3-ARTIFACT-PUBLICATION-001 and the Evidence Artifact Register: verify existing public links and versions, propose a public destination for selected local-only artifacts, preserve originals, and obtain explicit authorization before any public upload. Prefer scientific repositories for large datasets and packages. Record correspondence, integrity, permissions and link verification; disclose access limitations for restricted material. Do not expose local paths or assume Actions links are permanently public.

Do not rerun closed experiments to populate website content.

## 10. Interactive demonstrators

### Full Chain

Audit the existing Python engine, browser implementation, contracts, fixtures and tests before migration.

Preserve the original implementation as a behavioral reference.

Establish functional equivalence before introducing functional extensions.

Keep accessible transformations, reachability, possible trajectories, concrete execution, outcomes and observer-contextual value assessment distinct.

Do not present the prototype as a validated implementation of the canonical scientific function or as a causal prediction engine.

### Integrated TGCV demonstrator and VALUE interaction

Build one integrated demonstrator, not two independent applications. Full Chain provides the transformation engine for the modeled system, construction of the accessible transformation space, exploration and selection of trajectories, and the remaining TGCV chain operations.

Structure the single guided user journey according to the phases of the VALUE methodological framework. Make the TGCV engine capabilities available at the appropriate points in that journey; users must not experience a transition between separate Full Chain and Value Explorer applications. Provide the interactions required by those phases, including context and purpose, value criteria, evaluation of alternatives and decision support. Value Explorer denotes interaction capabilities within this demonstrator, not a second engine or application. Do not assume an existing implementation.

Use canonical TGCV and VALUE sources. Exclude the fictional clinic case as a source of functional requirements.

Design the integrated experience jointly before developing new interaction capabilities. Maintain shared state and traceability across transformations, alternatives, decisions and value. Maintain methodological traceability and explicit assumptions. Do not conflate transformation analysis and value assessment.

The exact mapping between VALUE phases and TGCV operations and allocation of calculation responsibilities require a subsequent approved functional design based on canonical sources. Do not invent these mappings or treat the conceptual architecture as a final technical specification.

### Home Playground

Develop a lightweight interactive experience grounded in the accepted bounded synthetic evidence.

Preserve the distinction between scientific results and illustrative interaction.

Avoid implying that the Playground reproduces or extends the scientific experiment unless verified.

## 11. Accessibility and responsive design

Target WCAG 2.2 AA.

Validate:

- Semantic structure and heading hierarchy.
- Keyboard navigation and visible focus.
- Color contrast.
- Accessible names and labels.
- Responsive layouts.
- Reduced-motion preferences where applicable.
- Accessible interactive controls.
- Appropriate alternative text.

Do not rely exclusively on color to communicate meaning.

## 12. Dependencies and implementation quality

Use existing dependencies and shared components where practical.

Avoid introducing unnecessary frameworks or duplicated utilities.

Use npm as the package manager and npm ci for reproducible installations. Keep package-lock.json under version control. Preserve existing dependencies unless a technical justification supports a change. Obtain prior authorization for every new dependency and version update, including Astro and Starlight. Respect npm's optional dependency resolution. Use npm audit for security assessment; do not apply automatic fixes without authorization. Never manually modify node_modules. Limit global dependencies to environment tools. Maintain the validated Node and npm baseline.

Codex may inspect dependencies, analyze incompatibilities, perform authorized reproducible installations and propose improvements. Do not independently run npm update, npm audit fix, npm audit fix --force, npm prune, install new dependencies or change dependency versions. Local development authorization does not grant network access. Retain the seven optional WASM-related packages documented in Technical Baseline 7.4.2; do not remove them solely because npm reports extraneous. Preserve the lockfile. The exact cause of the classification remains unproven.

Preserve deterministic behavior where required by demonstrator contracts.

Keep implementation, configuration and content appropriately separated.

### Codex security profiles

Use tgcv-audit for read-only inspection and initial diagnosis; approval_policy is never. Use tgcv-dev only for authorized local implementation; approval_policy is on-request, with writes limited to the web project. Both profiles disable web_search and command network access, allow minimal system and NVM reads, and deny SSH and GitHub CLI configuration access. Maintain $HOME/.codex/tgcv-audit.config.toml and $HOME/.codex/tgcv-dev.config.toml outside Git with mode 600. Consult Technical Baseline section 7.3 for complete TOML and validation procedures. Verify effective restrictions, including real Codex sessions, before use. Do not expand permissions automatically. Launch from the project root using the verified profile: `codex --strict-config --profile tgcv-audit` for audit or `codex --strict-config --profile tgcv-dev` for development; both profiles have passed non-interactive real-session tests; interactive audit interface launch was reported by the user (source p. 85), without task execution evidenced; interactive development launch and effective interactive task execution remain to be verified separately before operational use. Non-interactive codex exec rejects approval requests. Use interactive TUI for human review of exceptional requests; do not switch to automatic review or change approval_policy to bypass rejection. Preserve the registered backup until explicitly authorized to remove it. Use supervised Git consolidation separately. Do not grant external source access until authorized and tested.

## 13. Development server

Use the existing Astro project and keep the development server bound to localhost. Use npm run dev for foreground development. The native Astro background launcher reproducibly times out in the tested WSL environment; do not modify Astro internals, dependencies or timeout to work around it. The validated alternative uses ASTRO_DEV_BACKGROUND=1 with nohup, the installed Astro entry point and .astro/dev.log redirection. Check that no server is active before launching; follow Technical Baseline 7.4.1 for the tested command and verify readiness, PID, localhost listener and HTTP response. Use native Astro dev status, logs and stop to manage the process; confirm port release after stopping. Do not expose the server to the network without authorization. Exit 143 after an intentional SIGTERM is expected. The root cause of the native launcher failure remains unproven.

Implement npm run dev:bg, dev:status, dev:logs and dev:stop in package.json only within a subsequently authorized technical work package to encapsulate this procedure. CD1 documentary consolidation does not authorize script implementation. Do not assume these scripts exist until implemented and validated. Preserve npm run dev, build and preview. Apply the dependency policy in section 12.

### Official Astro documentation

Full documentation: https://docs.astro.build

Consult these guides before working on related tasks:

- [Adding pages, dynamic routes, or middleware](https://docs.astro.build/en/guides/routing/)
- [Working with Astro components](https://docs.astro.build/en/basics/astro-components/)
- [Using React, Vue, Svelte, or other framework components](https://docs.astro.build/en/guides/framework-components/)
- [Adding or managing content](https://docs.astro.build/en/guides/content-collections/)
- [Adding styles or using Tailwind](https://docs.astro.build/en/guides/styling/)
- [Supporting multiple languages](https://docs.astro.build/en/guides/internationalization/)

## 14. Validation

Run the applicable checks defined in the Technical Baseline and the approved work package.

Run `npm run validate` from `web/` before requesting closure of an implementation task. The integrated validation command must execute type checking, linting, formatting verification, unit tests and production build in sequence.

Maintain strict validation. Do not suppress failures, bypass checks or silently remove or weaken failing tests.

Protect canonical documentation, editorial content and excluded artifacts from automated formatting. Respect the approved formatting scope and ignore configuration.

Introduce unit tests for actual functional requirements and relevant regression risks. Do not introduce artificial functionality solely to demonstrate testing capabilities.

Preserve approved behavior, content and design during refactoring. Verify regression equivalence where applicable.

Review the complete change set and resolve failures or report them for explicit decision.

Unit tests and successful compilation do not replace browser-based functional validation, accessibility checks or visual acceptance.

Use `npm run test:e2e` for functional browser tests in `tests/e2e/` and `npm run test:a11y` for accessibility tests in `tests/a11y/`. Keep these separate from Vitest and the integrated validate command. Use the shared Playwright configuration: Chromium, Firefox and WebKit across desktop 1440×900, tablet 768×1024 and mobile 390×844 CSS pixels; headless, one worker, zero retries, independent production preview on loopback port 4322, no server reuse. Keep generated reports and failure artifacts out of Git. Do not bypass missing tests or failures. WCAG 2.2 AA is the accessibility objective; automated checks do not certify conformance. Defer permanent visual baselines to PT0.6.

Review desktop, tablet and mobile layouts where applicable.

Do not report unexecuted checks as passed.

## 15. Publication

Use local development and authorized private previews.

Do not deploy or publish the website without explicit authorization. Local development, pushing to the public TGCV repository and deployment require separate authorization; a public branch is not a private preview.

Do not expose restricted research artifacts or personal filesystem paths.

## 16. Work package closure

Explicitly distinguish commands to execute now from informational or reference commands. Do not treat command catalogs as execution requests. Persist progress in GitHub during every conversation that advances the work, not at a future milestone or only when a document is complete. Analyze the work, identify decisions and requirements, update the affected documents directly, persist the changes, verify the remote reference and recovered content, and report results and pending items. Keep draft status explicit. Maintain the current Development Progress checkpoint together with the chronological record. If authorization is missing or writing fails, report the blocker and do not claim consolidation. Partial persistence does not establish completeness. Apply this rule throughout documentary consolidation and all four subprojects, within authorized branch and commit boundaries. GitHub is the source of truth, not conversation memory. Keep approved decisions, proposals and pending validations distinct. Do not claim implementation of designed-only features. Do not publish personal absolute paths, credentials or sensitive local configuration.

At the end of each activity or operational step, identify all affected master documents and operational instructions and update their relevant sections with approved decisions, requirements, procedures and verified results. Development Progress is the chronological record and continuity checkpoint, not a substitute for maintaining authoritative documents. Distinguish proposed, approved, implemented, verified and pending states. Persist and verify the affected documents in GitHub before declaring the activity closed; report any missing authorization or failed persistence as a blocker. Maintain documents progressively rather than deferring necessary updates to package closure. Final consolidation verifies coherence; it does not replace continuous maintenance. Avoid unnecessary duplication and preserve each document's purpose. Existing authorization boundaries remain in force.

Use an independent full local clone with its own Git metadata for TGCV-web, sharing the existing TGCV remote but not the historical repository's local Git metadata. Do not bypass sandbox restrictions to access linked worktree metadata. If Git fails due to external metadata, report the blocker and request supervised migration using Technical Baseline 7.3. Preserve the original worktree as a registered backup until Astro and both Codex profiles have been fully validated and explicit authorization to remove the backup has been obtained. Before moving a worktree, inspect ignored and untracked local assets, preserve non-regenerable resources, stop the development server and use git worktree move rather than a filesystem rename. If a move fails, stop, verify both directories and Git state, and resolve the blocker without sudo, forced moves or directory deletion. Move the verified independent clone to the final path only after confirming the backup is registered and the destination is absent. Do not alter unrelated worktrees, remote branches or historical prunable records. Verify Git operations and both security profiles in the final environment before development.

The web integration branch is strategy/tgcv-web-master. Use approved subproject or short-lived package branches from the latest consolidated state; do not create all branches in advance. Follow the nine-step workflow: synchronize safely, specify and obtain authorization, create a clean working branch, implement within scope, validate technically, review desktop, tablet and mobile locally, iterate, consolidate only after acceptance and explicit authorization, and close by updating affected masters and verifying remote state. Do not modify main.

Report implementation changes, source references, validation results, limitations, master-document updates and Git state.

Request review before closing a package when visual, editorial, scientific or strategic acceptance is required.
