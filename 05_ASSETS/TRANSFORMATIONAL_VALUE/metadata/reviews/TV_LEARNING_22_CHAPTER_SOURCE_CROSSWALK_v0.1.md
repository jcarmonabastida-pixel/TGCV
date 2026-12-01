# TRANSFORMATIONAL VALUE — 22-Chapter Source and Dependency Crosswalk

**Record ID:** TV-LEARNING-CHAPTER-CROSSWALK-001  
**Version:** 0.2  
**Date:** 2026-12-01  
**Branch:** `strategy/transformational-value-learning`  
**Baseline:** Detailed TOC v1.3; Learning Master Architecture v2.0; Content Registry current at 2026-12-01  
**Related records:** `TV_LEARNING_SOURCE_DEPENDENCY_AUDIT_v0.1.md`; `TV_VALUE_SOURCE_AUTHORITY_RECONCILIATION_v0.1.md`; `TV_LR_001_ENGLISH_VARIANT_RECONCILIATION_v0.1.md`  
**Status:** PRELIMINARY 22-CHAPTER CROSSWALK — OWNER REVIEW REQUIRED

## 1. Purpose and interpretation

This crosswalk maps each of the 22 proposed chapters to the source assets currently identifiable in the repository. It distinguishes:

- **Existing manuscript:** a bilingual chapter pair already exists in the book tree.
- **Substantive source available:** a source document or asset exists and can inform the chapter, but has not yet been adapted into a chapter manuscript.
- **Partial source coverage:** some principles or material exist, but important chapter content, references or operational detail remain to be developed.
- **Not yet evidenced in the Learning content set:** no dedicated chapter manuscript or sufficiently mapped source asset has yet been identified. This does not imply that no relevant material exists anywhere in the TGCV research repository.

A source being available does not make a chapter ready for drafting or publication. All sources require provenance, claim-boundary, terminology and bilingual checks. No manuscript, source methodology, scientific asset or registry entry is modified by this crosswalk.

## 2. Global findings

A dedicated source-readiness and claim-boundary map for Chapters 4–6 has now been added: [TV_CH_04_06_SOURCE_READINESS_v0.1.md](TV_CH_04_06_SOURCE_READINESS_v0.1.md). It checks the scientific sources against canonical GitHub `main`, distinguishes formal/conceptual results from bounded empirical evidence, and records the open value-link boundary. Its conclusions qualify the preliminary readiness labels below; it does not authorise drafting.

1. The repository contains three substantive bilingual chapter pairs: TV-CH-01, TV-CH-02 and TV-CH-03. They remain drafts.
2. No manuscript pair for Chapters 4–22 is currently registered or present in the book tree.
3. Part I has useful foundations in the first three chapters, the 24-term bilingual glossary, two diagrams and two bounded research notes. Coverage is uneven: the current reference registry has a strong systems-engineering foundation for Chapters 1–2 and bounded research sources for Chapter 3, but no complete source map yet for Chapters 4–6.
4. Part II has a substantial external source base: VALUE lifecycle v0.4, A1–A8 specifications v0.1, the CLINIC-001 v1.1 worked case, focused documentary reviews and Value Discovery Sprint v0.1. These assets are not yet integrated as registered chapter content and have no native-authored English pair in the reviewed source set.
5. Part III has conceptual support in the VALUE lifecycle and Learning/identity architecture, but not a complete governance manual, operational playbook, validated evaluation framework, deployed ValueLabOS or established community. Those absences are consistent with SR-07 and the programme's current status.
6. The current glossary and diagram inventory is weighted toward Chapters 1–3. Dedicated glossary terms, diagrams and references for most later chapters remain to be mapped or authored.
7. Learning is broader than the book. The architecture permits supplementary resources, and SR-10 establishes a wider Learning environment that may progressively include research notes, tutorials, exercises, workshops, courses and other learning experiences as adoption and programme maturity evolve. These are future resource types/opportunities, not a claim that such offerings currently exist.

## 3. Chapter-by-chapter crosswalk

### Part I — Understanding Transformation

| Chapter | Existing manuscript | Identified sources and reusable assets | Main dependencies / gaps | Preliminary readiness |
|---|---|---|---|---|
| **1. Thinking in Systems** | TV-CH-01 ES/EN, draft (v1.17 pair) | Existing chapter; glossary TV-TERM-002–016; references TV-REF-007 (Meadows), TV-REF-008 (INCOSE Systems Engineering Handbook), TV-REF-009 (NASA Systems Engineering Handbook); TV-DIA-002 may be considered where its water-network example supports explanation. | Preserve existing conceptual review. Verify every definition and reference against the actual claim; do not treat general references as authority for every editorial definition. Review overlap with Ch. 2 on system states, capabilities, relationships and behaviour. | Existing draft; source base comparatively strong. |
| **2. Transformation as a System Capability** | TV-CH-02 ES/EN, draft (v0.3 pair) | Existing chapter; glossary TV-TERM-007–022; references TV-REF-007–009; VALUE lifecycle may provide contrast only where it helps distinguish transformation from value-construction method, not as the source of TGCV definitions. | Preserve distinctions among change, action, operation, transformation, state and transition. Check dependency on Ch. 1 and forward hand-off to Ch. 3. Review terminology entries still marked draft. | Existing draft; source base comparatively strong. |
| **3. The Space of Accessible Transformations** | TV-CH-03 ES/EN, draft (ES v0.23 / EN v1.5) | Existing chapter; glossary TV-TERM-001, 023, 024; diagrams TV-DIA-001 and TV-DIA-002; references TV-REF-001–006; learning notes TV-LR-001 and TV-LR-002; TGCV Evidence→Claim Matrix and TR-131 source records cited by the notes. | Preserve §3.8 as substantive bounded evidence and its linked notes. Maintain limits: examined cases/domains only; no automatic claim of superiority, causal value effects, universal accessibility or generalisability. Confirm paired-language conceptual alignment and source versions. | Existing draft with bounded source readiness; not publication-approved. |
| **4. Conditions, Relations and Constraints** | None | Ch. 1 and Ch. 3 provide conceptual foundations; TV-DIA-002 (water-supply network relationships) may be reusable; INCOSE/NASA references TV-REF-008/009 provide systems-engineering background; TGCV Core/research sources on conditions, relations and constraints need explicit mapping. | Dedicated source-to-section map is missing. Identify canonical definitions for enabling/limiting conditions, complementarity, dependencies, coordination and constraints. Determine which examples are explanatory and which are evidence. Add relevant references and glossary entries. | Partial conceptual foundation; source mapping required before drafting. |
| **5. From Accessible Possibilities to Trajectories** | None | See `TV_CH_04_06_SOURCE_READINESS_v0.1.md`: current Core, Reachability Link / Trajectory Sufficiency Gate, TR-131/TSDA, and bounded C09/KGFS causal evidence. | Distinguish formal counterexamples, descriptive TSDA reconstruction and bounded real-world causal evidence. Section-level teaching sequence still required; no universal or value claim. | Strong conceptual/formal coverage plus bounded empirical support; not yet section-mapped for drafting. |
| **6. Transformation and Value: The Necessary Distinctions** | None | See `TV_CH_04_06_SOURCE_READINESS_v0.1.md`: current Core §6, Research Prospectus v0.2, cross-domain end-to-end map and Evidence→Claim Matrix v1.47 C10 boundary. | Need a dedicated external value-literature review and explicit treatment of valuation criteria, stakeholders, time horizon, contribution/attribution. Do not present a settled TGCV value function; `ΔT_acc → ΔV` remains open (C10 = HYPOTHESIS). | Partial source coverage; not ready for drafting. |

### Part II — Designing Value

| Chapter | Existing manuscript | Identified sources and reusable assets | Main dependencies / gaps | Preliminary readiness |
|---|---|---|---|---|
| **7. Understanding Value Construction** | None | VALUE lifecycle v0.4 §§2–3; TGCV–VALUE–ValueLabOS identity architecture; CLINIC-001 v1.1 for contextual examples; TV-CASE-001 is the approved single case identity (currently planned). | Establish clear distinction between value construction, value creation/capture/distribution/loss, and value measurement. Map supporting literature and terms; do not present VALUE's proposed definitions as settled external consensus. | Substantive conceptual source available; chapter mapping and references required. |
| **8. Introducing VALUE** | None | VALUE lifecycle v0.4 §§1–4, 9–13; identity architecture; Master Architecture §§2, 3 and 7; A1–A8 specifications for overview; TV-CASE-001 for the integrated illustration. | Reconcile framework, VCF/lifecycle, VSM, Value Architecture, A1–A8 and CCV/IVS terminology. Keep TGCV as research programme, VALUE as applied framework, Learning as learning environment and ValueLabOS as proposed ecosystem. Mark open decisions. | Strong source availability; adaptation and bilingual authoring required. |
| **9. ALIGN — Establishing Value Intent** | None | VALUE lifecycle v0.4 §§4, 6 (A1), 7 and 9; A1 specification in A1–A8 master specs; CLINIC-001 v1.1 §4; TV-CASE-001. | Map purpose, scope, stakeholder/affected-group identification, value criteria, decision rights, authority and G0. Clarify ALIGN as entry/alignment and governance, not a duplicated artefact or an additional phase in the numbered lifecycle. | Strong source availability; adaptation required. |
| **10. SENSE — Discovering Value Opportunities** | None | VALUE lifecycle v0.4 §§4, 6 (A2), 7 and 9; A2 specification; CLINIC-001 v1.1 §5; TV-CASE-001. | Map signals, needs, opportunity framing, evidence gaps, prioritisation and G1. Ensure discovery does not prematurely prescribe a solution or turn hypotheses into observed facts. | Strong source availability; adaptation required. |
| **11. CONNECT — Understanding the System** | None | VALUE lifecycle v0.4 §§5, 6 (A3), 7 and 9; A3 specification; CLINIC-001 v1.1 §6; TV-DIA-002 may be reused as a systems-relations illustration if appropriate; TV-CASE-001. | VSM is the single canonical model; views are not separate competing models. Map components, relations, flows, constraints, evidence and A3 proportionality. Define the chapter's VSM construction/interpretation content without creating a duplicate map for each phase. | Strong source availability; adaptation required. |
| **12. DESIGN — Developing Alternatives and Hypotheses** | None | VALUE lifecycle v0.4 §§4, 6 (A4/A7), 7; A4 and A7 specifications; CLINIC-001 v1.1 §7; TV-CASE-001. | Map alternatives, design principles, transformation requirements, value hypotheses, dependencies, risks, test design and A4 traceability to A3. Distinguish A7 design state from execution authorisation and delivery. | Strong source availability; adaptation required. |
| **13. Evidence Across the VALUE Lifecycle** | None | VALUE lifecycle v0.4 §§3, 6 (A5), 7 and 12; A5 specification; CLINIC-001 v1.1 §8 and review records; TGCV Evidence→Claim Matrix as a separate scientific-governance example only where boundaries are explicit. | Keep evidence transversal; A5 is an artefact, not a phase. Explain source quality, provenance, supporting/contradicting/inconclusive evidence, missingness, uncertainty and decision-dependent thresholds. Keep VALUE evidence rules distinct from TGCV scientific evidence governance. | Strong source availability; integration and careful boundary-setting required. |
| **14. DECIDE — Choosing and Authorising** | None | VALUE lifecycle v0.4 §§4, 6 (A6), 7 and 4.5; A6 specification; CLINIC-001 v1.1 §9 and decision/execution review; TV-CASE-001. | Map decision rights, criteria, evidence sufficiency, advance/test/reformulate/defer/stop and G4. Preserve explicit distinction between selecting an option, approving further design and authorising execution. | Strong source availability; adaptation required. |
| **15. ACT — Executing, Integrating and Adopting** | None | VALUE lifecycle v0.4 §§4, 6 (A7), 7 and 9; A7 specification; CLINIC-001 v1.1 §10 and A6–A8 review; TV-CASE-001. | Explain that ACT follows explicit competent authorisation. Distinguish plan, implementation, integration, adoption, monitoring, deviation and outcome. The clinic's execution remains hypothetical, not observed. | Strong source availability; adaptation required, with strict epistemic caveats. |
| **16. LEARN — Evaluating and Renewing Capability** | None | VALUE lifecycle v0.4 §§4, 6 (A8), 7, 8 and 12; A8 specification; CLINIC-001 v1.1 §11 and review records; TV-CASE-001. | Distinguish observed outcomes from invented case data, simulations and documentary learning. Map G6, adaptation, reuse and return to ALIGN. Do not present the clinic case as evidence of realised outcomes or effectiveness. | Strong source availability; adaptation required, with strict epistemic caveats. |
| **17. CCV, IVS and the Development of Value Capability** | None | VALUE lifecycle v0.4 §§2 and 8; A1–A8 specs only where they support capability-development evidence; CLINIC-001 v1.1 as illustration; SR-06 decision. | Preserve CCV as capability objective and IVS as exploratory proposal. No canonical IVS formula, weights, validated scale or required score. VALUE application must not require IVS calculation. More operational indicators and references remain to be mapped. | Partial-to-strong conceptual source; measurement content intentionally open. |

### Part III — Evolving Value

| Chapter | Existing manuscript | Identified sources and reusable assets | Main dependencies / gaps | Preliminary readiness |
|---|---|---|---|---|
| **18. Evaluating Value and Understanding Impact** | None | VALUE lifecycle v0.4 §§3, 7, 8.3 and 12; A5/A8 specs; CLINIC-001 v1.1 §§8, 11 and 14; TV-REF-001–003 provide specific published empirical studies and separate TGCV secondary reconstructions. | Needs an explicit evaluation source map and broader methodological references. Distinguish outputs, outcomes, impacts, contribution and attribution; counterfactual reasoning; time horizon; distribution; externalities; evidence limits. The clinic's invented outcomes are not evaluation evidence. | Partial sources; dedicated evaluation framework/reference work required. |
| **19. Governance, Integrity and Responsible Practice** | None | VALUE lifecycle v0.4 §§9–10; Master Architecture §§7–8; A1–A8 common traceability rules; existing TGCV governance documents only for clearly labelled scientific-governance comparisons. | Book scope is principles-led under SR-07. Map accountability, decision rights, evidence integrity, human/AI roles, privacy, safeguards and methodological change. Detailed operational procedures belong in a separate governance guide; do not imply a functioning VALUE standards body. | Partial conceptual source; detailed chapter synthesis required. |
| **20. Learning Systems and Organisational Evolution** | None | VALUE lifecycle v0.4 §§3, 10 and 11; Master Architecture §§5, 8 and 11; A8 specification; TV-CASE-001 as illustrative learning record. | Need sources and examples on organisational learning, knowledge reuse, routines, feedback, adaptive governance and anti-ritual practice. Distinguish a single intervention's learning from demonstrated organisation-wide capability change. Communities of practice remain a future possibility. | Partial sources; dedicated references and examples required. |
| **21. ValueLabOS: Supporting Application and Collaboration** | None | TGCV–VALUE–ValueLabOS identity architecture; VALUE lifecycle v0.4 §§11 and 12; Master Architecture §§2, 5, 9 and 10; VALUE prototype/design records if later verified. | Present ValueLabOS as proposed ecosystem, not a finished or required product. Separate framework from platform, map hypotheses and potential capabilities to evidence requirements, and explain human oversight. Verify current prototype status before making any capability claim. | Conceptual source available; product evidence and implementation status remain open. |
| **22. Community, Adoption and the Possibility of a Shared Standard** | None | VALUE lifecycle v0.4 §§10–12; Master Architecture §§8, 11 and 14; SR-07 decision; content governance/workflow documents. | Describe a conditional future path, not an existing community or standard. Need explicit adoption evidence criteria, contributor rights/licensing decisions, review model, representation and interoperability sources. Formal standardisation must remain a possibility, not a promised outcome. | Partial strategic source; governance and adoption evidence not yet established. |

## 4. Cross-cutting asset map

### 4.1 Registered content already available

| Asset ID | Current content | Main chapter use |
|---|---|---|
| TV-CH-01 | Bilingual draft | Ch. 1 |
| TV-CH-02 | Bilingual draft | Ch. 2 |
| TV-CH-03 | Bilingual draft | Ch. 3 |
| TV-TERM-001–024 | 24 bilingual draft glossary entries | Mainly Ch. 1–3; later chapters need additional mapping and terms |
| TV-DIA-001 | Accessible transformation-space sequence | Ch. 3; possible reference from Ch. 4–5 |
| TV-DIA-002 | Relationships and structure in a water-supply network | Ch. 1/4 and possible VSM illustration in Ch. 11, subject to fit |
| TV-LR-001 | Bilingual bounded methodological evidence note | Ch. 3; preserve its epistemic scope |
| TV-LR-002 | Bilingual bounded structural empirical evidence note | Ch. 3; preserve its epistemic scope |
| TV-BM-06 | Bilingual references/further reading | Whole book; currently registered references are weighted to Ch. 1–3 |
| TV-CASE-001 | Approved case identity; Spanish source exists, both language statuses planned | Ch. 7–17, especially lifecycle walkthrough; one identity shared by book and Learning |

### 4.2 VALUE source set

- `05_ASSETS/Business_Translation/VALUE_METHODOLOGY_LIFECYCLE_001.md` — v0.4, governing working architecture.
- `05_ASSETS/Business_Translation/VALUE_ARTIFACT_MASTER_SPECS_v0.1.md` — A1–A8 working specifications.
- `05_ASSETS/Business_Translation/VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md` — canonical working fictional case source for TV-CASE-001.
- Focused A1–A8, A3 proportionality, A6–A8 and case review records — documentary provenance, not alternative method definitions.
- `05_ASSETS/Business_Translation/VALUE_DISCOVERY_SPRINT_v0.1.md` — proposed supplementary applied experience; not a replacement for the lifecycle or evidence of pilot effectiveness.
- `05_ASSETS/Business_Translation/TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md` — identity and boundary source for TGCV, VALUE and ValueLabOS.

These source documents are not yet registered as book chapters or native bilingual Learning resources. Their inclusion requires explicit content identities/provenance and native-authored English adaptation where selected.

## 5. Priority gap register

| Priority | Gap | Affected chapters | Required resolution |
|---|---|---|---|
| P1 | Source mapping for conditions, constraints, relations and trajectory reasoning | 4–5 | Identify exact TGCV Core/research sources and supporting systems-engineering references; map claims and limits before drafting. |
| P1 | Value concept and TGCV-to-value boundary source map | 6–7 | Identify appropriate value literature and separate TGCV research claims from VALUE's proposed applied definitions. |
| P1 | Bilingual content identity and adaptation plan for VALUE source set | 7–17 | Define stable Learning/book content identities, preserve source provenance and plan native English authoring. |
| P1 | Chapter-level A1–A8, VSM and case cross-links | 8–16 | Build a section-level map from lifecycle/specification/case to each chapter; avoid duplicated artefacts and repeated full case. |
| P2 | Evidence/evaluation source map | 13, 16, 18 | Separate VALUE evidence method, TGCV scientific evidence governance and general evaluation literature. |
| P2 | CCV/IVS source and indicator boundaries | 17 | Map current definitions and explicitly list unresolved measurement questions; do not invent a scale. |
| P2 | Governance, organisational learning and adoption references | 19–20, 22 | Identify appropriate literature and keep book principles distinct from future operational guide/community arrangements. |
| P2 | ValueLabOS status and evidence inventory | 21 | Verify any current prototypes or demonstrated capabilities before describing them; otherwise keep statements at hypothesis/proposal level. |
| P3 | Glossary and diagram coverage beyond Chapter 3 | 4–22 | Identify terms/diagrams genuinely needed from chapter maps; assign IDs only after definitions and provenance are agreed. |
| P3 | Learning resource model beyond the book | Cross-cutting | Plan future content types (research notes, tutorials, exercises, workshops, courses) with separate identities and statuses, paced by adoption and programme maturity. |

## 6. Recommended sequence before drafting

1. **Part I source closure:** map Chapters 4–6 to exact TGCV Core/research assets and supporting literature, including claim-level boundaries.
2. **VALUE source integration design:** map lifecycle v0.4, A1–A8 specs and TV-CASE-001 to Chapters 7–17 at section level; establish provenance and bilingual authoring plan without copying canonical sources.
3. **Part III source design:** identify references and bounded examples for Chapters 18–22, while preserving SR-07 and future-state qualifications.
4. **Shared assets plan:** identify glossary terms, diagrams, references and supplementary Learning resources required by the chapter maps.
5. **Registry/navigation reconciliation:** only after content identities and chapter-level maps are agreed, register planned content units and their dependencies. Do not create empty chapter files.
6. **Owner review:** review this crosswalk and resolve material discrepancies before any new chapter drafting begins.

## 7. Non-actions and limitations

This crosswalk does not:

- approve or freeze the detailed contents;
- declare Chapters 4–22 ready for drafting;
- create empty chapter manuscripts or placeholders;
- alter the VALUE lifecycle, A1–A8 specifications or clinic case;
- translate VALUE source documents;
- change TGCV scientific governance or evidence status;
- claim that VALUE is validated, ValueLabOS is deployed, or a community/standard exists;
- implement Learning routes, reopen the preview PoC, deploy or publish the website.

**Conclusion:** the project has a solid manuscript and asset base for Chapters 1–3 and a substantial but not yet Learning-integrated source base for Chapters 7–17. The main development challenge is to map and qualify sources for Chapters 4–6 and 18–22, integrate the VALUE source set without duplication, and establish bilingual content identities. The 22-chapter proposal is therefore structurally supportable as a planning framework, but it is not yet fully source-reconciled or ready for wholesale drafting.

- **v0.2 — 2026-12-01:** Adds the dedicated Chapters 4–6 source-readiness map, reconciles source status against canonical GitHub `main`, and refines the preliminary readiness assessments without authorising drafting.


- **Chapter 4 section-map update — 2026-12-01:** [TV_CH_04_SECTION_SOURCE_MAP_v0.1.md](TV_CH_04_SECTION_SOURCE_MAP_v0.1.md) now maps all nine TOC sections to teaching claims, epistemic classifications, source roles, claim boundaries, Content Model checks and unresolved source gaps. Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING**. No TOC, Core or manuscript change is authorised.


- **Chapter 4 targeted source-gap research — 2026-12-01:** [TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md](TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md) adds four registered external references (TV-REF-010–013) and narrows coverage for information/data conditions, organizational/interorganizational arrangements and complementarity. Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING**; no manuscript drafting is authorised.


- **Chapter 4 source/asset verification — 2026-12-01:** [TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md](TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md) records precise NASA page locators, INCOSE section locators, reuse of existing glossary IDs, and TV-DIA-002's current Chapter 1 placement and draft status. Chapter 1/4 overlap is material: Chapter 4 should deepen analysis of conditions affecting candidate transformations, not repeat introductory system vocabulary. Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING**.


- **Chapter 4 editorial boundary approved — 2026-12-01:** the author approved the Chapter 1/Chapter 4 division recorded in [TV_CH_04_SECTION_SOURCE_MAP_v0.1.md](TV_CH_04_SECTION_SOURCE_MAP_v0.1.md) §11. Chapter 1 introduces system vocabulary and the water-network example; Chapter 4 analyses how conditions, dependencies, constraints and their combinations affect a specified candidate transformation. Chapter 4 does not repeat introductory definitions or duplicate TV-DIA-002; Chapter 5 retains sequence/reachability/trajectory analysis. TOC unchanged. Approval does not yet authorise drafting.
