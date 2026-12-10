# Accessible transformation space sequence

**Asset ID:** TV-DIA-001  
**Version:** 0.3  
**Status:** Draft — conceptual revision incorporated; visual and accessibility validation pending  
**Owner:** TRANSFORMATIONAL VALUE editorial project  
**Source format:** Mermaid flowchart  
**Purpose:** Distinguish the accessible transformation space from a transformation that is actually realised, the successor system state and the re-evaluated accessible space, while showing that next-period conditions also inform that evaluation.

## Source files and language variants

The diagram has two controlled language variants:

- Spanish: `source/accessible-transformation-space-sequence.es.mmd`
- English: `source/accessible-transformation-space-sequence.mmd`

Both variants use the same node identifiers, connections, symbols and analytical structure. Only reader-facing labels differ. The English file retains the original source path for continuity. Neither variant is described as language-neutral.

## Conceptual interpretation

The diagram expresses the analytical sequence used in Chapter 3:

`system state and relevant conditions → accessible transformation space → possible realisation → successor state → next accessible transformation space`.

The next accessible space is evaluated from both the successor system state `Sₜ₊₁` and the next relevant conditions `Cₜ₊₁, Lₜ₊₁`. These conditions are shown as an independent input: the diagram does not imply that a realised transformation produces all contextual conditions or constraints.

The arrows organise the analytical relationship. They do not assert a universal causal law. In particular, accessibility does not imply realisation, and the sequence does not imply that value necessarily follows. The diagram does not depict a complete trajectory or a value function.

The non-directional labelled connector to the distinction note marks a conceptual clarification, not an additional process stage.

The source is a shared conceptual teaching asset for the Spanish and English versions of Chapter 3. It is not derived from one empirical domain and does not claim that all systems share the same transformation semantics.

## Spanish reader-facing text

**Caption**

El espacio de transformaciones accesibles se evalúa a partir del estado del sistema y de las condiciones relevantes. Una transformación accesible puede realizarse o no; si se realiza, conduce a un estado sucesor. El siguiente espacio accesible se evalúa considerando tanto ese estado como las nuevas condiciones relevantes.

**Alternative text**

Diagrama horizontal con seis nodos de proceso o entrada: estado del sistema y condiciones relevantes iniciales; espacio de transformaciones accesibles; transformación realizada; estado sucesor del sistema; nuevas condiciones relevantes; y siguiente espacio de transformaciones accesibles. Una flecha continua conecta el estado inicial con la evaluación del espacio accesible. Una flecha discontinua indica que una transformación accesible puede realizarse o no. Si se realiza, conduce al estado sucesor. El siguiente espacio se evalúa a partir del estado sucesor y, de forma independiente, de las nuevas condiciones relevantes. Una conexión no direccional y etiquetada vincula el espacio accesible con una nota que distingue accesibilidad, realización, trayectoria, resultado y valor. Las flechas representan relaciones analíticas, no una ley causal universal.

## English reader-facing text

**Caption**

The accessible transformation space is evaluated from the system state and relevant conditions. An accessible transformation may or may not be realised; if it is, it leads to a successor state. The next accessible space is evaluated from both that state and the next relevant conditions.

**Alternative text**

A horizontal diagram with six process or input nodes: initial system state and relevant conditions; accessible transformation space; realised transformation; successor system state; next relevant conditions; and next accessible transformation space. A solid arrow connects the initial state to the evaluation of the accessible space. A dashed arrow indicates that an accessible transformation may or may not be realised. If realised, it leads to the successor state. The next space is evaluated from the successor state and, independently, from the next relevant conditions. A non-directional labelled connector links the accessible space to a note distinguishing accessibility, realisation, trajectory, outcome and value. The arrows represent analytical relationships, not a universal causal law.

## Publication checks

- [ ] Confirm the captions and alternative text against the final chapter wording in both languages.
- [ ] Render both language variants and confirm that node identities, connections and symbols are equivalent.
- [ ] Check that the rendered diagram remains legible at mobile and desktop widths.
- [ ] Confirm that mathematical symbols are accessible in the rendered alt-text experience.
- [ ] Confirm that colour is not required to interpret the diagram.
- [ ] Confirm that solid and dashed arrows are perceptibly distinct.
- [ ] Check contrast, type size and clipping.
- [ ] Confirm that the non-directional labelled connector is understood as a conceptual annotation, not a process step.
- [ ] Confirm third-party rights and select an explicit asset licence before publication.

The source files provide controlled Spanish and English variants. Captions and alternative text are maintained here as paired reader-facing metadata. Visual rendering, accessibility and chapter integration remain unverified.

## Chapter 3 figure 3.4

The manuscripts embed the enriched [ES SVG](source/accessible-transformation-space-sequence.es.svg) and [EN SVG](source/accessible-transformation-space-sequence.en.svg). The Mermaid variants above are preserved as conceptual sources and their hashes are checked in the [CH03 integration record](../../../metadata/reviews/illustration-validation/TV-ILLUSTRATION-CH03-INTEGRATION-001.md).

- ES alt text — Dos momentos de evaluación del espacio accesible, con realización opcional, estado sucesor y cambios independientes de las condiciones externas.
- EN alt text — Two assessments of the accessible space, with optional realisation, successor state and independently changing external conditions.
