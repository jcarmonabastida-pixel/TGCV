# Chapter 5 — Didactic Design
**Version:** 0.9
**Date:** 2026-12-07
**Status:** IN PREPARATION — SECTIONS 5.1–5.4 DESIGN OWNER-APPROVED; 5.5 PROPOSED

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

Sources: Core §§2,4; Chapter 4 §§4.5–4.8; reachability gate and Chapter 3 bounded formal distinctions. No new glossary entry or external empirical claim proposed. No manuscript drafting or publication authorised. Owner review pending.
