# Chapter 5 — Didactic Design
**Version:** 0.45
**Date:** 2026-12-09
**Status:** APPROVED DIDACTIC DESIGN — IMPLEMENTED IN PAIRED MANUSCRIPTS; CHAPTER EDITORIALLY CLOSED

## Current implementation and verification status

The approved design comprises nine sections, seven bilingual learning objectives, nine conceptual figures and one integrative exercise figure, with five exercise scenarios and seven activities. Implemented in approved ES and EN v1.0 (metadata-only promotion from ES v0.12 and EN v0.11). The source and asset verification record v1.0 records checks 1–9; technical SVG regression run 48196953333 passed. The exercise interpretation note concerning scenario D is retained in that verification record. Content Registry reconciliation commit 8acc3b82f6e6a3053ba9322b2e721ddd82742635 and bibliography reconciliation commit 75d806bedfd39f7ce31a5d41a1559ce3b3755f86 record current coverage. Future web integration must support enlargement of figures at narrow widths. Final chapter closure and publication are distinct; publication is not authorised.

## Historical design and approval record

The following sections preserve the approved design and its chronological preparation decisions. Statements about proposed assets, pending drafting, source retrieval or approvals describe the stage at which they were recorded, not current operational blockers. Current status is governed by the implementation summary above and TV_CH_05_SOURCE_AND_ASSET_VERIFICATION_v0.1.md. No didactic decision is reopened.

## 5.1 Possibilities, choices and actual transitions / Posibilidades, elecciones y transiciones efectivas

Purpose: bridge Chapters 3–4 to trajectories without repeating canonical definitions. Distinguish accessibility, selection, attempt, realisation and actual transition; these are analytical distinctions, not a mandatory sequence. Include deliberate decisions, automatic mechanisms and unintended changes.

Proposed structure:
1. From possibilities to choices / De las posibilidades a las elecciones.
2. From choice to realisation / De la elección a la realización.
3. Deliberate and non-deliberate transitions / Transiciones deliberadas y no deliberadas.
4. What can be inferred from a transition / Lo que podemos inferir de una transición.

Proposed fictional continuity example: remote pipe inspection; two accessible inspection alternatives under specified conditions, one selected, communications interruption before execution, reassessment of local storage or alternative procedure. Distinguish automatic response to pressure loss as a separate possible transition; no assumption that inspection itself changes pipe condition. Observation of successor state does not identify prior accessible set or causal mechanism.

Sources: Core §§2,4; Chapters 1–4, especially Chapters 2–3 and §4.8; approved glossary terms 018,020–024,026 where relevant. No new glossary entry or empirical claim required. Link existing definitions; no repeated research summaries. No dedicated illustration proposed for 5.1; reserve directed graph for 5.2. Maintain paired ES/EN scope. No manuscript drafting or publication authorised. Owner approved the section 5.1 didactic design, continuity example and decision to reserve the first illustration for 5.2 on 2026-12-07. This approval concerns design, not manuscript approval.

## 5.2 Transformation sequences and trajectories / Secuencias de transformaciones y trayectorias

Purpose: distinguish immediate accessibility, admissible sequences, reachability and trajectories. Use approved terms TV-TERM-025 and 026, link existing definitions. Admissibility must be assessed at each successive state under specified conditions, transition semantics and horizon, not solely at the initial state. Distinguish intended, admissible and realised paths; no guarantee of execution.

Proposed teaching sequence: (1) from individual transformations to sequences; (2) reachability relative to initial state and declared semantics; (3) trajectories as temporal sequences of states and transitions; (4) non-equivalence of accessible-set changes and reachable-state changes. Use redundant alternative transition as bounded formal counterexample, not empirical evidence.

Proposed illustration: directed graph S0→S1→S3→S5 and S0→S2→S4→S5; distinguish initial accessible transformations from later transitions by colour and labels; reachable states shown under a declared finite horizon of three transitions, fixed deterministic illustrative semantics and specified conditions. Exclude initial state from shaded region explicitly as depiction of nonzero-length reach, not a universal definition. Arrows are admissible transitions, not realised paths or causal proof. Final SVG, paired labels/captions/alt text and asset registration pending approval.

Proposed fictional pipe inspection example: prepare equipment, collect images, assess condition; alternative local or remote data handling only if each stage meets specified requirements. Distinguish information state from physical pipe condition; no assumption that inspection repairs pipe. A new alternative data-transfer method may reach an already reachable information state, without expanding reachable-state set under the specified model.

Sources: Core §4; reachability gate §§2–5,8–10; LaValle TV-REF-017 §2.1.1 candidate locator pending direct verification; Chapter 3 one-step potential reach distinction. No new glossary entry, empirical claim or manuscript drafting authorised. Owner approved section 5.2 and both explanatory illustrations on 2026-12-08. Second illustration: compare A→B via τ1 with A→B via distinct τ1 and τ2, holding represented states, transition semantics, horizon and subsequent possibilities fixed. More accessible alternatives, same reachable-state set in this bounded construction. Potential robustness, timing or dependency benefits require separate assessment. Both illustrations approved in concept; final bilingual SVG assets, captions, alt text and registration remain pending. External source passage verification remains a drafting gate. No manuscript or publication approval.

## 5.3 Branching, convergence, path dependence and reversibility / Ramificación, convergencia, dependencia de la trayectoria y reversibilidad

Purpose: distinguish alternative continuations, convergence relative to represented states, history-conditioned future possibilities and reversibility relative to variables, conditions and horizon. Same represented state does not imply identical costs, elapsed time, consequences or omitted conditions. Path dependence is not mere temporal order, nor necessarily lock-in or irreversibility. Historical effects may be represented in current state and conditions; no new Core primitive. Return to equivalent observable configuration does not necessarily restore original conditions or accessible set.

Proposed teaching blocks: branching and convergence; path dependence; reversibility; integrated fictional pipe inspection example. Compare local versus remote image processing reaching equivalent diagnostic information, with different retained skills, service dependencies or equipment commitments; these are stipulated possibilities, not necessary consequences. Returning to a previous procedure may require restoring resources or knowledge. Do not infer path dependence merely from distinct histories or different endpoints; explain a specified persistent mechanism and counterfactual alternatives.

Illustration proposals: (1) diamond A→B/C→D, convergence under declared representation; (2) A→B→D1 and A→C→D2 with different accessible sets, explicitly identify persistent mechanism in caption; (3) A→B→A return relative to selected variables, not full state restoration. Prefer first two as reusable bilingual SVGs; third is optional if prose suffices. Distinguish from 5.2 figures; no arrows as causal proof. Final assets pending.

Terminology proposal: consider path dependence / dependencia de la trayectoria for glossary, as a cross-chapter concept; proposed definition: property whereby prior events or sequences condition subsequent possibilities through persistent effects on relevant system states or conditions. Not a new Core primitive or universal law. Branching, convergence and reversibility explained locally, no new canonical entries proposed for those. Owner approved on 2026-12-08; registered as TV-TERM-027 in both languages and central registers.

Sources: Core §4; reachability gate; Arthur (1989) TV-REF-018 and Pierson (2000) TV-REF-019 for mechanism-specific historical dependence, not universal claims; direct passage verification remains a drafting gate. No manuscript drafting or publication authorised. Owner approved section 5.3 design, glossary definition and illustration approach on 2026-12-08. First two illustrations approved in concept; third optional. Final assets and direct source passage checks remain pending. No manuscript or publication approval.

## 5.4 Timing, delay, sequencing and windows of opportunity / Tiempo, demoras, secuenciación y ventanas de oportunidad

Purpose: explain temporal conditions of accessibility and admissible sequences; distinguish timing, duration, delay, sequencing, opportunity window and analytical horizon. Duration of execution differs from delay before effects or subsequent conditions become available. Ordering may allow concurrency; do not assume all transformations are sequential. Temporal availability does not imply value creation. A missed window need not imply permanent loss; later windows and alternatives require reassessment.

Teaching blocks: time as an accessibility condition; durations and delays; order and temporal coordination; opportunity windows and analytical horizon. Distinguish structural possibility from admissibility under specified temporal constraints. No universal taxonomy or new Core primitive.

Fictional pipe inspection continuity: assume a maintenance window from hour 3 to hour 5, inspection requires two uninterrupted hours entirely within it; preparation requires two hours and a subsequent one-hour waiting interval. Sequence A: preparation 0–2, wait 2–3, inspection 3–5; sequence B: preparation 1–3, wait 3–4, proposed inspection 4–6, violates window. Same order and durations; B is a proposed schedule, not an executed trajectory. Other conditions stipulated equal; no claim of actual industrial timing or impossibility of alternative schedules. A later window or alternative procedure could restore admissibility. Distinguish inspection completion from subsequent diagnostic information availability.

Illustration proposed: paired horizontal timelines with shared hour axis, labelled maintenance window and preparation/wait/inspection segments, explicit admissible versus inadmissible schedule. Final bilingual SVG, captions, alt text and registration pending approval. Use labels as well as colour. No additional glossary entry proposed; explain temporal concepts locally and link reachability and trajectory.

Sources: Core §4; Chapter 4 conditions and constraints; Fox & Long (2003) TV-REF-016 temporal action semantics as bounded formal analogy, exact passage pending; Meadows (2008) TV-REF-007 delays, exact passage pending; Sterman (2000) TV-REF-020 complementary reading only until full-text verification. No empirical claim, manuscript drafting or publication authorised. Owner approved section 5.4 didactic design and paired temporal schedule illustration on 2026-12-08. No additional glossary entries approved or required. Final bilingual SVG, captions, alt text and asset registration remain pending, as do direct bibliographic passage checks before drafting. No manuscript or publication approval.

## 5.5 Disruption, substitution and loss of possibilities / Interrupción, sustitución y pérdida de posibilidades

Purpose: connect Chapter 4 accessibility reconfiguration with continuity of trajectories and reachability. Distinguish disruption, loss of accessibility, substitution, loss of reachability and recovery as local analytical explanations, not a universal taxonomy or new Core primitives. Losing one accessible transformation does not necessarily eliminate reachability of a specified target; assess remaining admissible sequences from current state under specified conditions and horizon. Distinguish planned continuation from realised history; no assumption of permanent loss or equivalent cost, timing, risk or value.

Teaching blocks: interruptions during a trajectory; substitution and alternative sequences; loss of accessibility versus loss of reachability; recovery and reconfiguration. Fictional pipe inspection: communications failure after image acquisition interrupts planned remote transfer. Local storage and later retrieval may substitute only if available, compatible with information requirements and within relevant horizon. If neither route nor another admissible route exists, diagnostic information target is not reachable within the declared model and horizon; missing evidence is not proof of impossibility. Restoration of communications may restore an option, but reassess other conditions. Distinguish physical pipe state from information state.

Proposed illustration: three versions of diamond A→B/C→D, horizon two transitions, fixed deterministic illustrative semantics. Initial both branches available; second A→B unavailable, D remains reachable via C; third both outgoing transitions unavailable, D no longer reachable from A in this model. Later edges remain admissible conditional on their source states, not accessible from A. Grey nodes indicate not reachable from A; crossed dashed edges indicate lost accessibility. Use bilingual labels, captions and alt text; final SVG and registration pending. Complement section 5.2 expansion example without implying general monotonicity under changing semantics.

Sources: Core §§2,4; Chapter 4 §§4.5–4.8; reachability gate and Chapter 3 bounded formal distinctions. No new glossary entry or external empirical claim proposed. No manuscript drafting or publication authorised. Owner approved section 5.5 didactic design, continuity example and three-configuration comparative illustration on 2026-12-08. No additional glossary entries required. Final bilingual SVG, captions, alt text and registration remain pending. No manuscript or publication approval.

## 5.6 Feedback, adaptation and trajectory change / Realimentación, adaptación y cambio de trayectoria

Purpose: explain that realised transformations may change relevant states and conditions, and thereby subsequent accessibility, without assuming causal attribution from temporal comparison. Reuse Chapter 1 feedback loop definition TV-TERM-009; a closed causal mechanism must be identified, not merely a subsequent change. Adaptation is a local analytical explanation, not necessarily improvement, expansion, intentional action or a new Core primitive. Distinguish changed admissible continuations from actual subsequent trajectory.

Teaching blocks: evolving conditions along a trajectory; feedback and future possibilities; adaptation and reconfiguration; trajectory change. Fictional pipe inspection: image analysis identifies a suspected defect, changing the organisation's information state. Under stipulated rules, additional targeted inspection becomes admissible while routine continuation may be suspended. A subsequent inspection updates information and can revise the next inspection decision; describe a feedback mechanism only where the causal loop is explicitly stipulated. No inference of physical repair, confirmed defect or improved value from inspection alone.

Proposed bilingual SVG: two snapshots (S0,C0) and (S1,C1) connected by realised transformation tau1; accessible sets {tau1,tau2,tau3,tau4} and {tau1,tau2,tau4,tau5}. Explicitly stipulate repeatability of tau1 where relevant; retained, lost and added members labelled, equal cardinality four. Vertical associations denote accessibility assessment at each snapshot, not causal arrows. Horizontal arrow denotes realised transition, not proof that it caused all differences. This is not itself a feedback-loop diagram. Final assets, captions, alt text and registration pending approval.

Sources: Core §§2,4; Chapters 1,3,4; Meadows TV-REF-007 feedback and delays (direct passage verification pending); Sterman TV-REF-020 complementary reading pending full text; TGCV transformation-space dynamics analysis as bounded descriptive support, not causal evidence or general law. No new glossary entry proposed. No manuscript drafting or publication authorised. Owner approved section 5.6 didactic design, continuity example and dynamic accessibility illustration on 2026-12-08. No additional glossary entry required. Final bilingual SVG, captions, alt text and registration remain pending, as do direct bibliographic passage checks before drafting. No manuscript or publication approval.

## 5.7 Intended trajectories versus observed trajectories / Trayectorias previstas frente a trayectorias observadas

Purpose: distinguish admissible, intended, realised and observed trajectories as analytical perspectives, not new Core primitives. Intended sequences express plans, not guarantees of admissibility or execution; observations may incompletely or inaccurately represent realised history. Same accessible transformations need not determine selection or realised trajectory. Deviations are not necessarily failures; conformity is not proof of favourable outcome or value.

Teaching blocks: possibilities to planning; planning to realisation; realisation to observation; interpreting differences. Fictional pipe inspection: planned acquisition, remote transfer and analysis; interruption prompts local storage and later retrieval and analysis, conditional on admissibility. Both routes may reach the same specified diagnostic information state, without implying identical physical pipe state, cost, duration, risk or value. Logs and reports may establish some transitions but omit intermediate actions; absence of records is not proof of absence. Do not infer the original accessible set or causal explanation from observed history. Detailed uncertainty treatment reserved for 5.8.

Proposed bilingual illustration: three panels of the same stipulated deterministic graph, A→B→D→F and A→C→E→F, fixed conditions and three-transition horizon. First both admissible paths; second upper intended path dashed and highlighted; third lower observed path highlighted, explicitly assuming complete accurate records in this illustration only. Muted edges are model alternatives, not inferred from observation. Same represented target F does not imply equivalent trajectories. Final SVG, captions, alt text and registration pending approval.

Sources: Core §4; reachability/trajectory sufficiency gate; bounded TGCV selection-policy comparison with equal represented S,C,Tacc but different realised trajectories, not general predictive or causal support. Reuse trajectory and reachability glossary entries. No new glossary entry or external source proposed; public manuscript must avoid internal experiment acronyms. No manuscript drafting or publication authorised. Owner approved section 5.7 didactic design, continuity example and comparative illustration on 2026-12-08. No additional glossary entry required. Final bilingual SVG, captions, alt text and registration remain pending. No manuscript or publication approval.

## 5.8 Uncertainty and limits of trajectory inference / Incertidumbre y límites de la inferencia sobre trayectorias

Purpose: distinguish observation, inference, anticipation and causal demonstration; incomplete knowledge does not imply absence of possibilities. Five local analytical dimensions: state and conditions, accessibility, transition effects, selection, observation. No universal taxonomy or new Core primitives. Teaching blocks: uncertainty about possibilities; inference from observed trajectories; unrealised alternatives; anticipation of future trajectories; explanation and causal attribution. Distinguish model-relative admissibility from prediction and temporal association from causal identification. Explicit assumptions, scope and horizon; no probabilities without justified model or evidence.

Proposed bilingual illustration: two hypothetical deterministic models sharing observed A→B→C, with two-transition horizon and complete accurate records stipulated for the observed path only. Model 1 adds A→D; model 2 adds A→D, B→E, D→E. Solid teal observed edges, dashed copper model-postulated alternatives; alternatives are not established by observation. Same observation alone does not distinguish models. Complement 5.7 without duplicating its planning comparison. Final SVG, captions, alt text and registration pending approval.

Fictional pipe inspection: records show image acquisition, local retrieval and analysis. These records alone do not establish whether remote transfer or another channel was accessible, why local retrieval was selected, or what would have happened under another procedure. Check equipment, communications logs, storage, applicable requirements and timing; distinguish absence of evidence from evidence of absence. Causal attribution requires a suitable design and assumptions, not merely chronological reconstruction. No general causal or predictive validity claim. Distinguish bounded formal counterexamples and experimental findings from open general identification questions; no internal research acronyms in public manuscript. Sources: Core §§4,6; reachability/trajectory sufficiency gate; current evidence-to-claim matrix; Chapters 1–4 and sections 5.1–5.7. No new glossary entry or external source proposed; detailed causal methods outside scope. No manuscript drafting or publication authorised. Owner approved section 5.8 didactic design, continuity example and comparative illustration on 2026-12-08. No additional glossary entry or external source required. Final bilingual SVG, captions, alt text and registration remain pending. No manuscript or publication approval.

## 5.9 Chapter synthesis and reflection questions / Síntesis del capítulo y preguntas de reflexión

Purpose: integrate sections 5.1–5.8 in narrative synthesis without new concepts or claims. Reconfiguration of accessible possibilities may change possible evolution but does not determine realised trajectory or value. Cover accessibility versus selection and realisation; reachability via admissible sequences; branching, convergence and history-conditioned possibilities; timing and horizon; disruption and substitution; evolving conditions and feedback; admissible/intended/realised/observed perspectives; inference limits. Reachability and admissible trajectories are complementary views of admissible sequences, not successive causal stages. A conceptual integration sketch is a planning aid only, not an additional approved publication asset. No new glossary entries or references proposed.

Reflection questions grouped into four blocks: (1) can accessible cardinality increase without reachable-set expansion? (2) can an accessible transformation be lost while a target remains reachable? (3) why may trajectories reaching the same represented state have different consequences? (4) how can delays and opportunity windows affect admissibility? (5) how may realised transformations modify future possibilities? (6) why need adaptation not expand accessibility? (7) what additional evidence identifies unrealised alternatives? (8) why is accessibility insufficient to predict realised trajectory? (9) what evidence would support causal attribution of trajectory change to changed accessibility conditions? Questions should elicit reasoning rather than recall. Bridge to Chapter 6: reaching a state or following a trajectory does not by itself establish favourable outcomes or value; distinguish outcome and valuation context without preempting Chapter 6. Owner approved section 5.9 synthesis, nine reflection questions, Chapter 6 bridge and use of the integration sketch as a planning aid only on 2026-12-08. All nine numbered section designs are approved; learning objectives and application exercise remain pending. No manuscript or publication approval.

## Remaining preparation sequence — owner correction 2026-12-08

After section 5.9 approval, explicitly design and obtain owner approval of Chapter 5 learning objectives, before designing the application exercise. Objectives will appear at the beginning of both language manuscripts, with coordinated conceptual scope and observable learning outcomes. Cross-check objective coverage against sections, reflection questions and application exercise during the pre-drafting gate, alongside sources, terminology, content registry and illustrations. Then obtain drafting authorisation, draft and review paired language sections, and complete integrated editorial and technical closure. This adds an explicit preparation deliverable, not a tenth numbered chapter section. No drafting or publication authorised.

## Chapter 5 learning objectives — approved bilingual pair

Al finalizar el capítulo, el lector debería ser capaz de:

1. Distinguir entre las transformaciones accesibles, las seleccionadas y las efectivamente realizadas.
2. Analizar la alcanzabilidad de estados mediante secuencias admisibles de transformaciones, bajo condiciones y horizontes de análisis especificados.
3. Interpretar la ramificación, la convergencia, la dependencia de la trayectoria y la reversibilidad en la evolución de un sistema.
4. Analizar cómo el tiempo, las demoras, las interrupciones y las alternativas de sustitución pueden modificar las posibilidades de continuar una trayectoria.
5. Comprender cómo las transformaciones realizadas, los mecanismos de realimentación y la adaptación pueden reconfigurar las posibilidades futuras del sistema.
6. Distinguir entre trayectorias admisibles, previstas, realizadas y observadas, e interpretar las diferencias entre ellas.
7. Reconocer los límites de la información disponible y de las inferencias explicativas, predictivas y causales sobre las posibilidades y las trayectorias de un sistema.

By the end of this chapter, the reader should be able to:

1. Distinguish between accessible, selected and actually realised transformations.
2. Analyse the reachability of states through admissible sequences of transformations under specified conditions and analytical horizons.
3. Interpret branching, convergence, path dependence and reversibility in the evolution of a system.
4. Analyse how timing, delays, disruptions and substitution alternatives may affect the possibilities for continuing a trajectory.
5. Understand how realised transformations, feedback mechanisms and adaptation may reconfigure the system's future possibilities.
6. Distinguish between admissible, intended, realised and observed trajectories, and interpret the differences between them.
7. Recognise the limitations of available information and of explanatory, predictive and causal inferences about a system's possibilities and trajectories.

Editorial traceability only: OA1→5.1; OA2→5.2; OA3→5.3; OA4→5.4–5.5; OA5→5.6; OA6→5.7; OA7→5.8; 5.9 integrates all objectives. OA identifiers not reader-facing. Place objectives at chapter opening in both manuscripts. Exercise design and cross-check must assess coverage of all seven objectives; no claim of validated assessment or predictive competence. No new glossary entries, sources or illustrations required. Owner approved all seven learning objectives and their Spanish and English formulations on 2026-12-08. Next: design and approve the application exercise, then cross-check coverage and sources before drafting authorisation. No drafting or publication authorised.

## Chapter 5 application exercise — approved design

Continue fictional Chapter 4 remote pipe inspection. Target: diagnostic information satisfying stipulated requirements, not repair, safety improvement or value. Two candidate sequences: preparation 1h, image acquisition 2h, then remote transfer 1h and platform receipt 0.5h OR local storage 0.5h and retrieval 2h, followed by analysis 1h. Totals 5.5h and 6.5h. Initial horizon 7h from start, sequential operations, no additional waits or overlap; all other requirements stipulated satisfied. Images remain available at branch point. A: both routes admissible. B: communications unavailable after acquisition, local route remains admissible. C: B with 6h horizon, neither route reaches target within horizon, assuming no other routes in declared model. D: B with compatible alternative retrieval taking 1h instead of 2h, total 5.5h; assess also under 6h horizon to demonstrate restored reachability. Explicitly stipulate enabling conditions and availability at branch point; no real-world timing claims. E: partial records of acquisition, local retrieval and analysis, insufficient to identify original possibilities or causal explanation. Distinguish E as separate observation task, not evidence that A–D occurred.

Tasks and objective coverage: OA1 distinguish accessible, selected and realised operations; OA2 calculate durations and admissible sequences and reachable target in A–D; OA3 compare branching and convergence, discuss hypothetical persistent loss of remote capability or retained local skills only if stipulated, and whether returning to represented information state restores prior conditions; OA4 compare B/C/D timing, disruption and substitution; OA5 identify lost/added possibilities and propose a conditional feedback mechanism whereby diagnostic information influences next inspection and new inspection updates information, distinguish adaptation from improvement; OA6 compare intended remote route, stipulated realised local route in B and partial records E; OA7 identify missing evidence and limits of counterfactual, predictive and causal inference. Provide concise guided reasoning, not a validated assessment or industrial procedure. No new glossary entries or references. Reuse earlier diagrams where useful; proposed exercise sequence and timing sketches are planning aids, final asset decision at cross-check. Coordinate ES/EN and keep all quantities and assumptions identical. Owner approved the application exercise, five scenarios and seven activities on 2026-12-08. All nine section designs, seven bilingual learning objectives and application exercise are approved. Next: integrated pre-drafting cross-check, including direct source passage verification, terminology, registry, objective coverage, exercise assumptions and final illustration selection and asset requirements. Drafting requires separate authorisation; publication not authorised.

## Pre-drafting exercise and illustration cross-check — 2026-12-08

Exercise arithmetic independently checked: A remote 5.5h/local 6.5h within 7h; B remote unavailable/local 6.5h within 7h; C remote unavailable/local 6.5h exceeds 6h; D remote unavailable/local 5.5h within 6h. E independent partial observation task. Horizon measured from preparation start; images remain available at branch point; alternative retrieval enabled before needed; no additional candidate routes within stipulated model. All seven objectives covered at design level, not validated assessment. Activity 3 explicitly asks about reversibility and persistent mechanisms of path dependence; no new scenario or changed approved objective.

Final asset selection owner-approved: nine conceptual SVG figures: 5.2 two (admissible sequences/reachability; different accessible alternatives same reachable set); 5.3 two (branching/convergence; persistent history-conditioned possibilities), omit optional third reversal graph and explain reversibility in text; 5.4 one paired timeline; 5.5 one three-configuration graph; 5.6 one before/after accessibility composition; 5.7 one three-perspective comparison; 5.8 one observational equivalence comparison. No new figure in 5.1 or 5.9. Exercise uses one compact sequence diagram and duration/condition table; omit separate results chart to avoid duplication and revealing answers before tasks. Exercise diagram is an additional tenth figure, approved by the owner. All figures require paired ES/EN SVG, captions, alt text, consistent labels, accessible contrast, non-colour cues, explicit semantics and horizon where applicable, registry IDs and link verification. No final assets created. Exercise and asset selection review does not authorise manuscript drafting. External source verification record v0.4 exists but direct external retrieval provenance must be checked before reliance; no claim of independent external re-verification in this operation. Registry and terminology reconciliation pending.

Owner approval — 2026-12-08: all ten figures (nine conceptual and one exercise diagram), twenty coordinated ES/EN SVG assets and the construction criteria are approved. Exercise consistency and objective coverage checks complete at design level. Final SVG creation, registration and verification remain pending. Bibliographic provenance and editorial registry reconciliation remain open; manuscript drafting and publication are not authorised.

## Bilingual design gate — 2026-12-08

The seven approved paired learning objectives were compared directly: equivalent concepts, modal strength, analytical scope and learning expectations. No wording changes required. The shared exercise specification governs both languages, including all durations, horizons, enabling assumptions and separate partial-observation scenario E. This is design-level coordination, not verification of as-yet unwritten bilingual exercise prose or SVGs. Ten figures registered as planned TV-DIA-003–012; final assets, captions and alt text pending. Terminology and content registry reconciled; shared source readiness updated. External passage provenance remains unresolved: previous reported retrievals cannot substitute for independently inspectable source evidence. Do not mark the bibliography gate closed or begin drafting on this record alone. No manuscript or publication authorisation.

## Drafting authorisation — 2026-12-08

Owner explicitly authorised closure of preparation and start of paired drafting. Begin with opening, approved objectives, introduction and 5.1, which requires no new external citation. The source map v0.7 reports direct retrieval, but independently inspectable retrieval evidence is not available in the current record; confirm before using affected external passages in 5.2–5.6. This limitation does not affect the Core-based 5.1. Review both manuscripts before proceeding to 5.2. No publication authorised.

## Paired manuscript review — 2026-12-08

Owner explicitly approved the chapter opening, seven learning objectives, introduction and section 5.1 in both languages (ES commit 77582440745b623ddb1813d64959bd6b0d8ffe49; EN commit e23db610522c9f4d50d075b23328fbcc2503f959). Proceed to 5.2, preserving approved text. Confirm external passage provenance before citation; construct and review paired diagrams TV-DIA-003 and TV-DIA-004. No chapter closure or publication authorised.

## Section 5.2 paired editorial approval — 2026-12-08

Owner approved both v0.3 manuscripts (ES 0573c6f5de844201a010a228fd63c39f0c63fef7; EN bbb2d62c64757a6117e30a04888d3badd211370a), including the canonical definition formatting and the two illustrations. Use the Chapter 2 blockquote convention (bold linked term, blank quoted line, canonical definition) for new canonical definitions in subsequent sections and chapters. Preserve approved prose. Final SVG rendering and external passage provenance remain technical verification tasks: prior claims of direct LaValle retrieval cannot be independently substantiated from the available retrieval record. Before drafting externally supported path-dependence claims in 5.3, verify Arthur and Pierson passages or explicitly agree a Core-only scope. No publication authorised.

## Section 5.3 paired editorial approval — 2026-12-08

Owner explicitly approved section 5.3 in both languages, including figures 5.3 and 5.4 (ES manuscript 748ead3ffed9865e0f35e46343b4c9176bc6f53a; EN manuscript 0027e63b1090a1d5649008780436fd3a388b3ffd). Preserve approved prose; final visual checks remain pending. Proceed to 5.4 under approved design. External passage provenance must be supported by actual retrieved evidence before new citations. No publication authorised.

## Section 5.4 paired drafting — 2026-12-08

ES 5aa4b4fed55e20b1368f9505888b1f83c000dc07; EN 2dc400af8dda34f8ddbeb8b86220a50c3114488a. Figure 5.5 paired SVGs created and reread. Original passages of Meadows pp.38–39 and Fox & Long section 5.1 directly retrieved. Sections 5.1–5.3 preserved. Owner review of 5.4 pending; final visual verification pending. No publication authorised.

## Section 5.4 editorial approval — 2026-12-08

Owner accepted section 5.4 following presentation of the paired manuscripts and figure 5.5. ES 5aa4b4fed55e20b1368f9505888b1f83c000dc07; EN 2dc400af8dda34f8ddbeb8b86220a50c3114488a. Preserve approved prose. Final SVG rendering and independent substantiation of external passage retrieval remain technical verification items. Next: section 5.5 under approved design. No publication authorised.

## Section 5.5 paired drafting — 2026-12-08

ES 82f30f8e1b62b503ce3377719243e79c4d028312; EN 04bf49afebd4e3f26f94536b06fb4002bead1c6b. Figure 5.6 paired SVGs created and reread. No new glossary entries or external citations. Sections 5.1–5.4 preserved. Owner review of 5.5 and final visual verification pending. No publication authorised.

## Section 5.5 editorial approval — 2026-12-08

Owner accepted the paired section 5.5 drafts and figure 5.6. ES 82f30f8e1b62b503ce3377719243e79c4d028312; EN 04bf49afebd4e3f26f94536b06fb4002bead1c6b. Preserve approved prose. Final SVG rendering and outstanding external-source provenance checks remain pending. Next: section 5.6 under approved design. No publication authorised.

## Section 5.6 paired drafting — 2026-12-08

ES 6530ae5ba2830ee868ca09cc1c702a2ce42c4b06; EN d1647eafb8dad4a65a6d3b0ce9540722fc5318bf. Figure 5.7 paired SVGs corrected for missing closing text tags, nesting checked and reread (ES 87bf7129fefc69de92581f14a2a455d5a899769b; EN 14467dd16d2471a407ad0f734a359ee5172b6781). Existing feedback-loop glossary links verified. No new external citations or canonical terms. Sections 5.1–5.5 preserved. Owner review and final rendering pending; earlier external-source provenance checks remain pending. No publication authorised.

## Section 5.6 editorial approval — 2026-12-08

Owner accepted paired section 5.6 and figure 5.7. ES 6530ae5ba2830ee868ca09cc1c702a2ce42c4b06; EN d1647eafb8dad4a65a6d3b0ce9540722fc5318bf. Preserve approved prose and corrected SVGs. Final rendering and outstanding external-source provenance checks remain pending. Next: section 5.7 under approved design. No publication authorised.

## Section 5.7 paired drafting — 2026-12-08

ES f04793ac1765541593402c0b7d0584df4d96c97f; EN 13582c9757eff1eedfecd08d28e17506a847956c. Figure 5.8 paired SVGs created and reread. No new canonical terms or external citations. Sections 5.1–5.6 preserved. Owner review and final rendering pending; earlier external-source provenance checks remain pending. No publication authorised.

## Section 5.7 editorial approval — 2026-12-08

Owner accepted paired section 5.7 and figure 5.8. ES f04793ac1765541593402c0b7d0584df4d96c97f; EN 13582c9757eff1eedfecd08d28e17506a847956c. Preserve approved prose and diagrams. Final rendering and outstanding external-source provenance checks remain pending. Next: section 5.8 under approved design. No publication authorised.

## Section 5.8 paired drafting — 2026-12-08

ES 071a32d23ce034682069e68c3c806ad8510b0bca; EN 75be660bdca94c0700bcf6960016e150bce32acd. Figure 5.9 paired SVGs created and reread (ES 6fef63ef18abc55ba4b91e86e934adccdf6dcd13; EN 75616ed066f148d83b25f76047cdfc8eeab4bc3f). No new canonical terms or external citations. Sections 5.1–5.7 preserved. Owner review and final rendering pending; earlier external-source provenance checks remain pending. No publication authorised.

## Section 5.8 editorial approval — 2026-12-08

Owner accepted paired section 5.8 and figure 5.9. ES 071a32d23ce034682069e68c3c806ad8510b0bca; EN 75be660bdca94c0700bcf6960016e150bce32acd. Preserve approved prose and diagrams. Final rendering and outstanding external-source provenance checks remain pending. Next: section 5.9 under approved design, followed by integrative exercise and chapter closure checks. No publication authorised.

## Section 5.9 paired drafting — 2026-12-08

ES a03e4ab22644917b5b8bac2bffeeadf611748b3b; EN 88196ff700e0edcec64e3d29886256b7849adb63. Narrative synthesis, nine reflection questions in four blocks and bridge to Chapter 6. No new terms, references or diagrams. Sections 5.1–5.8 preserved. Owner review pending; integrative exercise and final technical and source-provenance checks remain outstanding. No publication authorised.

## Section 5.9 editorial approval — 2026-12-08

Owner accepted paired section 5.9. ES a03e4ab22644917b5b8bac2bffeeadf611748b3b; EN 88196ff700e0edcec64e3d29886256b7849adb63. All nine sections editorially approved. Preserve approved prose. Next: paired integrative exercise and figure 5.10 under approved design. Final rendering and external-source provenance checks remain pending. No publication authorised.

## Integrative exercise paired drafting — 2026-12-08

ES ca616696a641bc6538f893120e816bfec4e6e97a; EN 85877067a0cdf1963f339cf57c7ad81f3727f48e. Figure 5.10 paired SVGs created and reread (ES 6eed699e17b16ab45b97bdc58d2ef937c8e7af44; EN 19e01a2baea15b7275018fe7a0b89e0b5d55b28e). Seven activities, five scenarios, identical durations and conditions. No answer chart, new terms or references. Sections 5.1–5.9 preserved. Owner review, visual verification and external-source provenance checks pending. No publication authorised.

## Integrative exercise editorial approval — 2026-12-08

Owner accepted paired exercise and figure 5.10. ES ca616696a641bc6538f893120e816bfec4e6e97a; EN 85877067a0cdf1963f339cf57c7ad81f3727f48e. All nine sections and exercise editorially approved. Preserve approved prose. Next: integrated closure checks, including actual primary-source retrieval and correction of unsupported prior provenance assertions, terminology, bilingual equivalence, links, exercise consistency, SVG rendering and registry reconciliation. Chapter not technically closed; no publication authorised.
