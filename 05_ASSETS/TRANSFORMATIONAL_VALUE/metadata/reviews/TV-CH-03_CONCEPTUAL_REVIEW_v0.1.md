# TV-CH-03 — Conceptual Review

**Review ID:** TV-CH-03-CR-001  
**Content unit:** TV-CH-03  
**Scope:** Section-by-section conceptual review of the paired Spanish and English originals  
**Branch:** `strategy/transformational-value-learning`  
**Review started:** 2026-11-30  
**Status:** IN PROGRESS — CR-01 resolved; CR-02 owner-approved, integrated and verified

## Review protocol

This record follows the chapter-level conceptual review and correction cycle in §11 of `TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md`. Findings, decisions, integration and verification are tracked separately. A section review does not constitute approval of the whole chapter.

## CR-01 — §3.1: bridge from an action catalogue to a candidate transformation space

**Status:** RESOLVED — owner approved treatment; integrated and verified  
**Languages:** Spanish and English  
**Location:**
- ES: `book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md`, §3.1
- EN: `book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md`, §3.1

### Finding

The section title promises to explain the move “from a catalogue of actions to a space of possibilities”, but the opening moves directly to a set of candidate transformations. It does not explain the conceptual transition from actions to transformations or why an action catalogue is an insufficient representation.

This matters because Chapter 2 §2.1 explicitly distinguishes an action from a transformation: an action does not by itself establish that the system underwent a transformation. Without a bridge, the title may imply that actions and transformations are interchangeable, or leave the reader unclear about what is being transformed when the analysis moves from a list to a space.

A second precision issue is that the candidate is described as an identifiable change that “could occur” / “podría producirse”. Read alongside §3.2, this could be understood as already asserting possibility or accessibility. The chapter needs to keep the candidate as an object proposed for analysis, whose accessibility is assessed separately; candidate status alone does not establish feasibility, possibility under specified conditions, or accessibility.

### Rationale and governing sources

- Detailed TOC v0.3, Chapter 3 purpose and §3.1 learning step: move from a catalogue of actions to a space of possibilities.
- Master Architecture v0.7, Part I: distinguish capabilities, candidate transformations, accessible transformations, conditions and realised transformations.
- Content Model & Editorial Workflow v0.6, §§8 and 11: preserve the distinction between transformation and action, candidate and accessible transformation; review both original language versions as a paired content unit.
- Chapter 2 §2.1 (ES/EN): an action is something performed by an actor or element; an action does not by itself imply a system transformation.
- Chapter 3 §3.2 (ES/EN): accessibility is assessed through specified conditions and an accessibility predicate; candidate status and accessible status must not be conflated.

### Proposed treatment

Retain the approved heading and add a concise explanatory bridge that:
1. treats an action catalogue as a possible initial inventory of what actors or elements do, not as the transformation space itself;
2. explains that actions may contribute to, trigger, or maintain conditions for transformations, but do not map one-to-one onto system transformations;
3. defines candidate transformations as identifiable changes formulated for examination, without presuming that they are feasible or accessible;
4. makes clear that the subsequent accessibility assessment in §3.2 determines which candidates belong to the accessible space under the specified state, context and constraints.

Keep the Spanish and English passages independently and naturally authored, with equivalent conceptual scope. Do not introduce new formal notation in §3.1 or duplicate the formal definition in §3.2.

### Decision

**Approved by owner on 2026-11-30.** Retain the heading and add a bridge explaining the distinction between an action inventory and a transformation space; clarify that candidate status does not establish feasibility, conditional possibility or accessibility. Apply equivalent conceptual treatment in both language versions without introducing new formal notation or duplicating §3.2's formal definition.

### Integration

Integrated into both Spanish and English §3.1. The revised text explains (a) the role and limits of an action catalogue; (b) the lack of a necessary one-to-one mapping between actions and transformations; (c) candidate transformations as explicit objects of analysis; and (d) the separation between candidate formulation and subsequent accessibility assessment.

### Verification

Post-write retrieval verification completed. The two manuscripts were retrieved from the editorial branch and checked for the approved conceptual distinctions and section boundaries. Chapter status remains `draft`; resolving CR-01 does not constitute approval of the whole chapter.

## CR-02 — §3.2: meaning and assessment of accessibility

**Status:** RESOLVED — owner approved treatment; integrated and verified  
**Languages:** Spanish and English  
**Location:**
- ES: `book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md`, §3.2
- EN: `book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md`, §3.2

### Finding

The section already contains the essential analytical structure: `T_acc = F(S,C,L)`, a candidate-specific predicate, the separation from downstream outcomes, and a distinction between established accessibility, established inaccessibility and an undetermined assessment. These elements should be retained.

Two points nevertheless need greater precision:

1. **Accessibility versus realisation.** The opening sentence defines accessibility as the satisfaction of conditions “for its realisation” / “for its realisation”. That wording may be read as if accessibility were a claim that the transformation has been or will be realised. Chapter 2 §2.8 has already established that a transformation may be possible under specified conditions without being planned, attempted, executed or confirmed. §3.2 should therefore define accessibility as a present, condition-dependent assessment of whether a candidate transformation is within the system's reach—not as a statement that it has been realised.
2. **Predicate truth versus evidential determination.** The predicate is written as binary (`P_τ(S,C,L)=1` for membership), while the following paragraph correctly notes that available evidence may be insufficient to determine its status. The section should state explicitly that the predicate's truth condition is distinct from the analyst's ability to establish its truth from available evidence. “Undetermined” is an epistemic assessment, not a third truth value silently added to the predicate and not equivalent to zero.

A related wording point should be checked while editing: `C` and `L` must remain analytically distinguishable. `C` denotes contextual conditions; `L` gathers relevant constraints, resources and operating conditions for the assessment. The text should not suggest that these are independent ontological primitives or that their categories are necessarily mutually exclusive in every application.

### Rationale and governing sources

- Detailed TOC v0.3, Chapter 3 purpose and §3.2: distinguish candidate transformations from accessible transformations.
- Master Architecture v0.7, Part I and claim boundaries: possibility, accessibility, decision, authorisation, execution, adoption, outcome and value must remain distinct.
- Content Model & Editorial Workflow v0.6, §11: review both original language versions as a paired content unit; resolve conceptual choices before integration.
- Chapter 2 §2.8 (ES/EN): possibility under specified conditions is distinct from planning, authorisation, attempt, execution and confirmed result.
- Chapter 3 §3.1 (ES/EN): candidate status does not establish feasibility, conditional possibility or accessibility.

### Proposed treatment

Retain the equation and the candidate-specific predicate. Refine the opening definition so that accessibility is described as the system's condition-dependent reachability of a candidate transformation under the specified state, context and relevant constraints/resources/operating conditions; explicitly state that this does not mean the transformation has been selected, attempted, executed or realised.

Add a concise clarification that:
- the predicate expresses a binary condition for a defined candidate and specified assessment context;
- the evidence-based classification of that condition may be established as satisfied, established as not satisfied, or undetermined;
- undetermined describes the limits of the assessment evidence, not a third predicate truth value and not a value of zero.

Preserve the ex-ante/outcome-independent requirement. Keep `S` as the ontological starting point and `C` and `L` as analytical inputs to the accessibility assessment, not additional ontological primitives. Do not introduce the detailed operational rules of a particular empirical domain or duplicate Chapter 4's treatment of conditions and constraints.

### Decision

**Approved by owner on 2026-11-30.** Define accessibility as a condition-dependent assessment of whether a candidate transformation is within the system's reach, not as evidence of selection, planning, attempt, execution or realisation. Retain the binary candidate-specific predicate and distinguish its truth condition from the analyst's evidence-based ability to determine it. “Undetermined” is epistemic, not a third truth value and not zero. Preserve the analytical distinction between (C) (contextual conditions) and (L) (constraints, resources and operating conditions), without treating them as independent ontological primitives.

### Integration

Integrated into §3.2 of both Spanish and English manuscripts. The opening definition now describes conditional availability within the system's reach and explicitly separates accessibility from selection, planning, attempt, execution and realisation. The evidential paragraph states the binary truth condition and distinguishes it from evidential determination, including the epistemic meaning of “undetermined”.

### Verification

Post-write retrieval verification completed for both language versions and this review record. The equations, outcome-independence requirement, and analytical roles of (S), (C) and (L) were retained. Chapter status remains `draft`; resolving CR-02 does not constitute approval of the whole chapter.

## CR-03 — §3.3: temporal comparison of accessible transformation spaces

**Status:** OPEN — finding recorded; owner decision required before manuscript correction  
**Languages:** Spanish and English  
**Location:**
- ES: `book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md`, §3.3
- EN: `book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md`, §3.3

### Finding

The section correctly presents accessibility as conditional and time-dependent, and it explicitly qualifies the sequence as an analytical organisation rather than a universal or exclusively internal causal dynamic. Two clarifications would make the temporal account more precise and easier to follow:

1. **Comparability across time.** Comparing (T_{acc,t}) with (T_{acc,t+1}) is meaningful only if the system boundary, analytical scope, candidate-transformation descriptions and accessibility criteria remain sufficiently consistent across the two assessments. If any of these are changed, the change must be made explicit; otherwise, an apparent expansion, contraction or reconfiguration may reflect a change in the way the system or candidates were described rather than a change in accessibility.
2. **Meaning of (T_{real,t}).** The sequence uses (T_{real,t}) without defining it in the chapter. The symbol is used in the TGCV candidate formal specification for the transformation actually realised at time (t), distinct from the full accessible space (T_{acc,t}). A reader should not have to infer this meaning from the equation. It should be explained briefly in prose, without importing the detailed formalism or implying that every accessible transformation is realised.

The current caveat about external/contextual changes should be retained. The section should also avoid implying that every observed successor-state change is necessarily caused by one realised transformation alone.

### Rationale and governing sources

- Detailed TOC v0.3, Chapter 3 purpose and §3.3: accessibility is conditional, contextual and time-dependent.
- Master Architecture v0.7, §2.2: possibility, accessibility, decision, authorisation, execution, adoption, outcome and value must remain distinct; no universal causal chain is implied.
- Content Model & Editorial Workflow v0.6, §§7 and 11.3: preserve bilingual conceptual equivalence and resolve substantive choices before manuscript integration.
- Chapter 2 §2.8 (ES/EN): possibility under specified conditions is distinct from execution and confirmed result.
- Chapter 3 §3.2 (ES/EN): accessibility is assessed ex ante and independently of downstream outcomes.
- `03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_FORMAL_SPEC_001.md` §3–4 (main): candidate formal specification defines (T_{real,t}) as the transformation actually realised at (t), and explicitly characterises the transition formalism as descriptive rather than causal. This source is used only to clarify the symbol already present in §3.3; its candidate status does not confer scientific or ontological status on the book's exposition.

### Proposed treatment

Retain the three-part temporal sequence and the existing qualification that it is descriptive, not a universal dynamic or causal law. In both language versions:

1. Add a concise explanation that (T_{real,t}) denotes the transformation actually realised at time (t), if any, and is distinct from the set or space of transformations accessible at that time. Do not imply that all accessible transformations are realised.
2. Add a concise comparability condition before interpreting temporal differences: the system boundary, analytical scope, candidate descriptions and accessibility criteria should remain consistent enough across assessments to support comparison. If they change, record the change and qualify the comparison.
3. Preserve the point that context and external conditions may also change the accessible space, and that an observed state transition should not automatically be attributed to a single internal transformation.

Do not add a universal metric for (Delta T_{acc}), a new ontological primitive, or a causal claim. Keep the Spanish and English texts independently and naturally authored.

### Decision

Pending explicit owner decision. No manuscript changes have been made for CR-03.

### Integration and verification

Not started. To be completed only after the decision is recorded.
