# TV-CH-03 — Conceptual Review

**Review ID:** TV-CH-03-CR-001  
**Content unit:** TV-CH-03  
**Scope:** Section-by-section conceptual review of the paired Spanish and English originals  
**Branch:** `strategy/transformational-value-learning`  
**Review started:** 2026-11-30  
**Status:** CONCEPTUAL REVIEW OF §§3.1–3.10 COMPLETED — CR-01/CR-02 RESOLVED; CR-03 WITHDRAWN; CR-04/CR-05 INTEGRATED AND VERIFIED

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

## CR-03 — §3.3: revisión de accesibilidad condicional, contextual y temporal

**Status:** WITHDRAWN — previous correction to the analytical sequence acknowledged; no additional correction authorised or required from this review pass  
**Languages:** Spanish and English  
**Location:**
- ES: `book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md`, §3.3
- EN: `book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md`, §3.3

### Review clarification

The initial CR-03 proposal incorrectly reopened the analytical sequence as though it were a new unresolved issue. The owner clarified that this sequence had already been corrected in the chapter. The proposed CR-03 additions are therefore withdrawn; they must not be treated as an outstanding manuscript correction or as a decision the owner is expected to make.

The current §3.3 passages in both languages have been retrieved and checked against the detailed TOC, Master Architecture and Content Model. They address conditionality by system state and conditions, contextual dependence, temporal change in accessibility, comparison of accessible spaces at successive moments, and the qualification that the sequence is an analytical organisation rather than a universal or exclusively internal causal dynamic. Contextual and external changes are explicitly retained.

This review pass does not authorise further changes to the sequence or additional formalisation. Any genuinely new issue must be grounded in a specific passage and a demonstrated conflict with the governing documents, not inferred merely because an elaboration could be added.

### Resolution

No manuscript changes. CR-03 is withdrawn and closed as a duplicate/reopened issue. The chapter remains in `draft`; this closure is not chapter approval.


## CR-04 — §§3.4–3.5: development of capability, resources, knowledge and institutional conditions

**Status:** INTEGRATED AND VERIFIED  
**Languages:** Spanish and English

### Finding

The original §3.4 consisted of three short bullets naming capability/knowledge, resources and operational readiness. It did not explain how these dimensions contribute to the accessibility assessment, how they differ, or why nominal possession does not establish operational availability. Section §3.5 contained only a single bullet on permission and authority and did not develop rules or institutional conditions. The two sections therefore did not fulfil the explanatory purpose promised by the Detailed TOC.

### Proposed treatment and scope

Develop both sections as explanatory prose in the paired originals:
- §3.4 explains system-level capability, resource sufficiency and availability, explicit and tacit knowledge, and operational readiness.
- §3.5 distinguishes permissions/access rights, authority/responsibility, rules/procedures and institutional conditions, including dependencies on actors outside the analytical boundary.
- Both sections distinguish the actual condition from the evidence available to assess it and preserve an undetermined classification where evidence is insufficient.
- The additions must not redefine the formal accessibility predicate, conflate accessibility with selection or execution, or present the dimensions as a universal checklist.

### Integration and verification

The treatment was integrated into both manuscripts. Post-write retrieval confirmed the expanded sections and their conceptual equivalence. The Spanish manuscript is version 0.22 at the intermediate integration and the English manuscript 1.4; subsequent §3.6 integration advanced the current versions further, as recorded below.

## CR-05 — §3.6 and §3.9: technical feasibility distinction and duplicate empty heading

**Status:** INTEGRATED AND VERIFIED  
**Languages:** Spanish and English

### Finding

Section §3.6 was too compressed to explain the distinction between technical feasibility and practical accessibility or how it relates to §§3.4–3.5. In §3.9, an empty heading (“Supuestos y decisiones de representación” / “Assumptions and representation decisions”) immediately preceded a second heading covering the same subject, creating a duplicate structural label.

### Decision and treatment

Expand §3.6 to distinguish technical feasibility from the wider, condition-dependent assessment of practical accessibility. Cross-reference the capability/resource/readiness and permission/authority dimensions in §§3.4–3.5. Clarify that relevant dimensions depend on the domain and candidate transformation, and that insufficient evidence remains undetermined. Remove only the empty duplicate heading in §3.9; retain the substantive representation and operationalisation discussion.

### Integration and verification

Both language versions were updated. Post-write retrieval verified:
- the expanded §3.6 explanation and its references to §§3.4–3.5;
- preservation of the distinction between accessibility, selection, planning and execution;
- removal of the duplicate empty heading in both languages;
- preservation of the substantive §3.7–§3.10 content and the bounded evidence qualifications.

## 14. Review of §§3.4–3.10 and paired-language reconciliation — 2026-11-30

The paired Spanish and English sections were reviewed against the Detailed TOC v0.4, Master Architecture v0.7, Content Model & Editorial Workflow v0.7, and the existing CR-01/CR-02 decisions.

- **§3.4:** the new explanation distinguishes system-level capability, resources, knowledge and operational readiness. It does not equate resource existence with availability or capability with execution.
- **§3.5:** permissions, authority, rules and institutional conditions are distinguished; external institutional dependencies are not automatically attributed to the system's control.
- **§3.6:** technical feasibility is treated as one dimension of practical accessibility, not as its synonym. The section preserves the ex-ante and evidence-sensitive assessment.
- **§3.7:** expansion, contraction, reconfiguration and substitution remain distinct; latent accessibility is not treated as an ungrounded or merely imaginable possibility.
- **§3.8:** the set/structural representation, identity comparisons and scalar descriptors remain qualified. Cardinality is not treated as a complete measure of structure or capability. The bounded evidence passages retain their different inferential scopes.
- **§3.9:** accessibility, realisation, trajectory, outcome and value remain separate; the representation and inference limitations are preserved. The duplicate empty heading was removed as recorded in CR-05.
- **§3.10:** synthesis, reflection questions, fictional application exercise and transition to Chapter 4 remain aligned with the chapter's purpose and the preceding sections.

The Spanish and English originals retain equivalent conceptual scope and the same sequence. Each version is independently phrased. No further conceptual correction was identified in §§3.7–3.10 in this pass. CR-03 remains withdrawn and closed; no changes were made to §3.3 or its already-corrected analytical sequence.

## 15. Current manuscript identity and remaining gates

| Language | Current canonical manuscript SHA | Version |
|---|---|---|
| Spanish | `0793f2c5925f60ed34885021fda368c314c03239` | 0.23 |
| English | `d6c46866a04cda2f0d452788f362dce4b602f0f1` | 1.5 |

**Review outcome:** the previously resolved CR-01 and CR-02 remain closed; CR-03 remains withdrawn; CR-04 and CR-05 are integrated and verified. The paired conceptual review now covers §§3.1–3.10.

**Remaining gates:** final editorial approval; specialist review of the chapter's TGCV scientific and empirical claims under the relevant scientific governance; and any applicable subject-matter and publication checks. The chapter remains `draft`. This record does not establish causal, predictive, universal or value claims beyond the bounded evidence already described.


## 16. Editorial phase policy update — 2026-11-30

The Content Model & Editorial Workflow v0.7 now defines the current solo-author and open-community workflow. The earlier list of final editorial approval and specialist review as remaining gates is superseded as a condition for public draft publication. Independent systems-engineering and TGCV scientific/evidence review are desirable, optional feedback paths, not general publication stoppers.

The author remains responsible for proportionate self-review, exact evidence traceability, bounded claims, explicit epistemic status and cross-language consistency. Community feedback is invited. Scientific governance remains binding: this policy does not alter C10 or any other scientific status, authorise scientific execution, or establish causal, predictive, universal or value claims. Chapter status remains `draft`.
