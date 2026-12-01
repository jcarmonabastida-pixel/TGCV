# Learning Publishing PoC — Chapter 3 Preview Plan and Source Readiness

**Identifier:** TV-POC-LEARNING-001  
**Version:** 0.1  
**Date:** 2026-12-01  
**Status:** SOURCE PACKAGE IDENTIFIED — LOCAL PREVIEW NOT YET EXECUTED  
**Branch:** `strategy/transformational-value-learning`  
**Authority:** Master Architecture §22 — Limited authorisation for Learning Publishing PoC preview  
**Related specifications:** Content Model & Editorial Workflow §15/§18; TGCV Web Learning Experience v0.2; Learning Publishing and Release Contract v0.1

> This record operationalises the already-authorised, narrowly bounded Chapter 3 PoC. It does not authorise production implementation, public preview, publication, paid services, final framework selection or changes to canonical chapter content.

---

## 1. Authorised objective

Build and test a temporary **local, non-production, non-public** preview of the existing Chapter 3 content package in Spanish and English.

The PoC tests whether the current canonical material can be rendered as a readable bilingual book experience with:
- desktop and mobile reading layouts;
- book/chapter navigation and language pairing;
- the existing conceptual diagrams and their bilingual captions/accessibility descriptions;
- working chapter, glossary and reference links;
- metadata and content identity preservation;
- basic accessibility and responsive behaviour.

This is a technical publishing/reader-experience test. It is not a review or validation of the scientific propositions in Chapter 3.

## 2. Source package recovered from GitHub

All sources below were fetched from `strategy/transformational-value-learning` on 2026-12-01. Blob SHAs identify the exact recovered files.

| Component | Canonical path | Source identity |
|---|---|---|
| Chapter 3 — ES | `book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md` | `TV-CH-03`, v0.23, blob `0793f2c5925f60ed34885021fda368c314c03239` |
| Chapter 3 — EN | `book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md` | `TV-CH-03`, v1.5, blob `d6c46866a04cda2f0d452788f362dce4b602f0f1` |
| Registry | `metadata/content-registry.yml` | schema 0.1, blob `76a19267a0745d42da7dffae46f64ae8549104f3` |
| Detailed TOC | `TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md` | v0.4, blob `4eceec077b687529c8726590b7635b5c5aa75575` |
| Diagram TV-DIA-001 — ES | `assets/diagrams/TV-DIA-001/source/accessible-transformation-space-sequence.es.mmd` | blob `8e42c3e3aa6ab94001d3b4f647339f95f433f630` |
| Diagram TV-DIA-001 — EN | `assets/diagrams/TV-DIA-001/source/accessible-transformation-space-sequence.mmd` | blob `19c3fb4374abadc1334c4f498e20f0d4600f9a41` |
| Diagram TV-DIA-002 — ES | `assets/diagrams/TV-DIA-002/source/system-relationships-water-network.es.mmd` | blob `f487d1df35b846843a85c8a5ad5ecc84a9726121` |
| Diagram TV-DIA-002 — EN | `assets/diagrams/TV-DIA-002/source/system-relationships-water-network.en.mmd` | blob `7b3819de59e5b260ff37a1c76b2063d2835c7fdd` |

### 2.1 Source observations

- Both Chapter 3 manuscripts exist and share the language-neutral ID `TV-CH-03`.
- The chapter front matter identifies its language, content type, status, version, glossary concepts, references and related chapters.
- The content registry pairs the two chapter paths and identifies glossary terms `TV-TERM-001`, `TV-TERM-023`, `TV-TERM-024`, references `TV-REF-001`, `TV-REF-002`, `TV-REF-003`, `TV-REF-006`, and diagrams `TV-DIA-001` and `TV-DIA-002`.
- Both diagram source files exist in Spanish and English.
- The current chapter and registry statuses are `draft`. This is acceptable for the authorised private preview and prohibits treating the preview as a public release.
- The registry records diagram titles but does not expose a structured bilingual caption/alt-text field in the recovered entries. The PoC must test an explicit presentation-level caption and accessible description; it must not silently write those proposals into canonical chapter or registry files.

## 3. Provisional diagram presentation text for the PoC only

These descriptions are preview fixtures derived from the diagram source. They are not approved canonical captions and must not be copied into the book or registry without a separately authorised editorial change.

### TV-DIA-001

**Spanish caption:** De las condiciones del sistema al siguiente espacio de transformaciones accesibles.

**Spanish accessible description:** El diagrama muestra que el estado del sistema y sus condiciones relevantes permiten evaluar el espacio de transformaciones accesibles. Una transformación accesible puede realizarse o no. Si se realiza, modifica el estado del sistema; junto con las nuevas condiciones, ese estado sirve para evaluar el siguiente espacio accesible. Se distinguen explícitamente accesibilidad, realización, trayectoria, resultado y valor.

**English caption:** From system conditions to the next accessible transformation space.

**English accessible description:** The diagram shows how system state and relevant conditions inform the assessment of the accessible transformation space. An accessible transformation may or may not be realised. If it is realised, it changes the system state; together with the next relevant conditions, that state informs the assessment of the next accessible space. Accessibility, realisation, trajectory, outcome and value are explicitly distinguished.

### TV-DIA-002

**Spanish caption:** Relaciones y estructura de una red de suministro de agua.

**Spanish accessible description:** El diagrama representa una red de suministro de agua formada por depósito, tratamiento, estación de bombeo, red de distribución y zonas de consumo. También muestra los flujos de medición, supervisión y control, los ajustes de válvulas y las dependencias externas de energía y mantenimiento.

**English caption:** Relationships and structure in a water supply network.

**English accessible description:** The diagram represents a water-supply network consisting of a reservoir, treatment, a pumping station, a distribution network and demand zones. It also shows measurement, monitoring and control flows, valve adjustments, and external dependencies on electricity and maintenance.

## 4. PoC implementation boundary

Permitted:
- temporary local preview code and generated local artefacts;
- evaluation of one or more candidate technologies, including Starlight if useful;
- local rendering of the two existing chapter manuscripts and the two existing diagram pairs;
- temporary test-only fault injection in a disposable copy to verify that missing language pairs and broken links are detected;
- desktop/mobile and accessibility inspection;
- documentation of commands, versions, outcomes and limitations.

Not permitted:
- production site implementation or migration;
- public hosting, public indexing or an open preview URL;
- paid services, domain registration or subscriptions;
- final framework selection;
- expansion to other chapters or a complete Learning site;
- edits to the canonical Chapter 3 content, diagrams or registries under this PoC;
- changes to TGCV scientific governance or claims.

The local preview must be isolated and labelled **PRIVATE PoC — NOT PUBLISHED**.

## 5. Test matrix

| ID | Test | Expected result | Status |
|---|---|---|---|
| POC-01 | Load paired Chapter 3 ES/EN manuscripts | Both render with correct language, title and shared ID | NOT RUN |
| POC-02 | Navigate between language counterparts | Switch preserves chapter identity and lands on the counterpart | NOT RUN |
| POC-03 | Render TV-DIA-001 in ES/EN | Correct source variant, caption and accessible description per language | NOT RUN |
| POC-04 | Render TV-DIA-002 in ES/EN | Correct source variant, caption and accessible description per language | NOT RUN |
| POC-05 | Resolve glossary links | All three chapter glossary links resolve to the correct language entry | NOT RUN |
| POC-06 | Resolve references | Four chapter reference IDs resolve to the correct bibliography resources | NOT RUN |
| POC-07 | Validate metadata and content ID | No mismatch in `TV-CH-03`, language, title, type or route pairing | NOT RUN |
| POC-08 | Desktop reading layout | Navigation, reading column and contextual links are usable | NOT RUN |
| POC-09 | Mobile reading layout | Drawer/navigation and reading content work without prose overflow | NOT RUN |
| POC-10 | Keyboard and semantic accessibility | Heading order, focus, language metadata and diagram descriptions are usable | NOT RUN |
| POC-11 | Fault injection: remove EN counterpart in disposable fixture | Validator fails with a bilingual-pairing error | NOT RUN |
| POC-12 | Fault injection: break one internal link in disposable fixture | Validator fails with a link-resolution error | NOT RUN |
| POC-13 | Draft/public boundary | Preview displays a private/not-published notice; no public deployment/indexing path exists | NOT RUN |
| POC-14 | Source traceability | Preview report records exact Git commit and source blob identities | NOT RUN |

A test is marked PASS only after the actual rendered result and the relevant output are inspected. A specification or successful build command alone is not a test PASS.

## 6. Current execution status and blocker

**Execution status: NOT STARTED.**

The GitHub connector can retrieve the canonical sources and their blob identities, but the current local execution container has no mounted repository checkout and cannot resolve `github.com` for a Git clone (`git ls-remote` failed with a DNS/network resolution error). Therefore no local preview has been built and no PoC test has been executed.

This is an environment-access blocker, not a defect in the book sources and not a failed PoC test. Do not mark any test as PASS or infer that the preview exists.

The next technical action, once a repository checkout is available in the authorised local execution environment, is to pin the exact source commit, materialise this Chapter 3 package, build the private local preview and execute POC-01–POC-14. No broader implementation or public deployment is required.

## 7. Exit criteria

The PoC is complete only when:
- all mandatory tests POC-01–POC-14 have inspected outcomes;
- defects are recorded and classified as content, metadata, renderer, accessibility or environment issues;
- any code or configuration changes remain isolated to the PoC;
- the exact source commit, tool versions, commands and output identities are recorded;
- limitations and unresolved issues are explicit;
- a short evaluation states whether the tested approach is suitable for the next design decision, without selecting the final framework by default.

Completion of this PoC does not authorise production implementation, public release, migration or final framework selection.

## 8. Change history

- **v0.1 — 2026-12-01:** Recovered the authorised Chapter 3 bilingual package and diagram sources; defined preview-only caption/accessible-description fixtures, a 14-test matrix and the current local execution blocker. No canonical manuscript or asset was changed.
