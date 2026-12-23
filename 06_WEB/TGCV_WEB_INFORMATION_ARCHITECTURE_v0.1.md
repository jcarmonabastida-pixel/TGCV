# TGCV — Web Information Architecture

## DEC-WEB-EXPERIMENTA-001 · 2026-12-18 · Alcance vigente de Experimenta

Dirección reserva Experimenta/Experiment al Demostrador Integrado TGCV como experiencia única, con espacio de trabajo protagonista. El Playground permanece en Home; TGCV Cross-Domain Demo no se presenta aquí; Aplicaciones se retira de esta página al resolverse mediante el MOI vinculado a investigación aplicada; Full Chain y Value Explorer no se exhiben como productos autónomos. ValueLabOS se mantiene como cuestión estratégica abierta (no eliminar del libro ni anunciar disponibilidad). Esta enmienda prevalece sobre las referencias históricas incompatibles a Labs & Applications, catálogo y dos secciones de Experimenta. Los criterios de composición/Copy y la implementación siguen pendientes; se conserva el diseño F4, PT4.10/PT4.11 y sus reservas. Véase [DEC-WEB-EXPERIMENTA-001](DEC-WEB-EXPERIMENTA-001.md).

## Lectura normativa consolidada · DEC-WEB-QA-RECON-001 · 2026-12-15

Dirección aprueba preservar el diseño revisado y distinguir requisitos vigentes de antecedentes. Las enmiendas aprobadas prevalecen únicamente en las materias que modifican; el resto de requisitos permanece aplicable. En particular, DEC-WEB-NAV-002 sustituye las disposiciones históricas sobre el desplegable global Aprende/Learn por un enlace directo ES/EN; no afecta a los controles documentales propios de Starlight. AJ-13 sustituye los destinos provisionales de Aprende en Home, Explora e Investiga por /aprende/ y /en/learn/. AJ-14 fija el título Home «De las posibilidades al valor» / «From possibilities to value» sin punto final. AJ-12 conserva foco visible y subrayado al hover/foco. Las referencias anteriores incompatibles se conservan exclusivamente como historial, no como requisitos de implementación o QA. No se modifican las restantes decisiones, composición, identidad, copy, cobertura ni puertas de aceptación. Véase [expediente de reconciliación](development/work-packages/EXEC-002/DEC-WEB-QA-RECON-001.md).
**Identifier:** TGCV-WEB-IA-001  
**Version:** 8.13<br>
**Date:** 2026-12-14  
**Status:** STRATEGIC DESIGN — WORKING DOCUMENT  
**Parent reference:** `06_WEB/TGCV_WEB_MASTER_BRIEF_v0.1.md` v5.35<br>
**Branch:** `strategy/tgcv-web-master`  
**Purpose:** Convert the approved working orientation of the TGCV Web Master Brief into a coherent information architecture, navigation model, page system and staged publication plan.  
**Authority:** This is a web-design artifact. It does not modify TGCV scientific governance, canonical definitions, evidence status or execution authorization.

## Referencia vigente · 2026-12-14

[Referencia visual y técnica 159b177f](development/TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#aj-01-a-aj-05). Home Experience 3.71 y Explore Experience 2.5 mantienen rutas, orden y navegación. Investiga conserva su lugar. Dirección aprueba sus referencias específicas, con la aceptación del candidato pendiente.

## DEC-WEB-DESIGN-REF-001 · 2026-12-14

Se mantienen jerarquía, orden y destinos de P01 y P02. Las variantes locales se especifican en Home Experience 3.71 y Explore Experience 2.5.

## DEC-WEB-TYPOGRAPHY-001

Se mantienen rutas, orden e identidad. El ancho de navegación y lectura documental se adapta sin imponer la retícula de presentación. [P1–P5](development/TGCV_WEB_TECHNICAL_BASELINE.md#dec-web-typography-001).

## Home vigente · v8.9 · DEC-WEB-HOME-REF-001 · 2026-12-14

Hero → El potencial de los sistemas / The potential of systems → Cuatro conceptos que se complementan / Four complementary concepts → De las posibilidades al valor / From possibilities to value → De la exploración a la práctica / From exploration to practice → Descubre TGCV / Discover TGCV → Footer.

El titular abre directamente la propuesta, con río y dos CTA. La ilustración acompaña tres párrafos sobre el potencial. Las introducciones de conceptos y de participación enlazan las cuatro perspectivas y las cinco invitaciones equivalentes. El Playground distingue acceso, realización y valor antes de presentar los cinco ámbitos exploratorios. Introducción y cierre de ámbitos aprovechan el ancho de la cuadrícula. Se conservan identidad, rutas, navegación y pie.

Para Home prevalecen [Home Copy 2.18](TGCV_WEB_HOME_COPY_v0.1.md) y Home Experience 3.64. Son históricas todas las menciones anteriores a la pregunta inicial, rótulos y textos sustituidos, omisión de introducciones, maqueta, códigos visibles, estados y anchos incompatibles. Las demás decisiones siguen vigentes. [Especificación previa y antecedentes](https://github.com/jcarmonabastida-pixel/TGCV/blob/1d3377fabc22a4d4666ce11d01b13d2e2e525ff0/06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md).

Los nuevos rótulos son secciones internas en / y /en/. Se mantiene #playground y el destino de cada invitación.

---

> **Current information-architecture authority (2026-12-03):** Section 29 defines the current working direction: five action-oriented destinations in Spanish and English, a shorter Home, concise discovery pages built on a minimal Astro foundation with reusable TGCV components, Starlight detail pages, and the Learn / Experiment / Connect page systems. AstroWind is not the selected template; it may be consulted selectively as an external component reference. Sections 0–28 preserve previous architecture and decision history. Where they conflict with Section 29 on navigation, page roles, page hierarchy, visitor journeys or the selected implementation foundation, Section 29 and its latest change record supersede them. Compatible scientific, evidence, naming, licensing and publication constraints remain reusable.

## 0. Executive decision

The website should be designed as the public interface of an interdisciplinary research, systems-engineering and experimentation ecosystem focused on systems and their transformation spaces.

It must not be structured as a conventional consultancy website, an AI agency website, or a product landing page.

The information architecture follows this editorial progression:

`SYSTEMS → TRANSFORMATIONS → TRANSFORMATION-SPACE DYNAMICS → TRANSFORMATIONAL INTELLIGENCE → SYSTEMS ENGINEERING & EXPERIMENTATION → APPLIED SYSTEMS`

The website has two simultaneous jobs:

1. **Explain:** make the intellectual object, research programme and engineering orientation understandable.
2. **Enable exploration:** let visitors inspect research, methods, demonstrators, application contexts, tools and opportunities to participate.

The website should reveal the system behind the ecosystem, not merely list its departments.

## 1. Primary audiences and their questions

Audience definitions are provisional working hypotheses. They should be validated through interviews and usage evidence before being treated as established market segments.

| Audience | Primary question | Content they need | Desired next step |
|---|---|---|---|
| Systems researchers and academics | What is the research object and what is scientifically established? | TGCV, concepts, formal models, evidence, limitations, publications | Examine research and evidence |
| Systems engineers and architects | How can this perspective help model or reason about a system? | System boundaries, transformations, dependencies, constraints, engineering methods | Explore methods or a technical demonstrator |
| AI and software systems practitioners | How do tools, permissions, resources and environments alter what agents/systems can do? | Agentic systems, infrastructure, access conditions, trajectory examples | Inspect a case or experiment |
| Complex-systems and interdisciplinary researchers | How does the approach transfer across domains? | Application-Fit, cross-domain patterns, case comparisons | Explore an application domain |
| Developers and technical collaborators | What can be tested, reused, integrated or contributed? | Open Playground, tools, connectors, specifications, repositories | Try, inspect or contribute |
| Institutions and organisations with complex systems | Is there a relevant problem that can be represented and explored? | Applied Systems, case method, boundaries and evidence limits | Propose a scoped exploration |
| Students and wider curious audience | What does this mean, and can I see it working? | Clear introduction, visual explanations, glossary, interactive examples | Learn and explore |

Do not assume all audiences need the same entry point. The site should support both a conceptual route and a practical route.

## 2. Navigation model

### 2.1 Approved first-release navigation

The approved first-release navigation is:

1. **Explore** — conceptual entry, accessible explanation and the central software-migration example.
2. **Learning** — the complete *TRANSFORMATIONAL VALUE* book in Spanish and English, released together as one coherent edition, with book navigation, glossary/reference links and a community feedback route.
3. **Research** — TGCV, research questions, methods, experiments, evidence and limitations.
4. **Systems Engineering** — established engineering practices and their relationship to the TGCV research object.
5. **Transformational Intelligence** — the developing capability concept, its candidate dimensions, boundaries and relationship to AI.
6. **Value Construction** — VALUE as a complementary applied framework, its lifecycle and a clearly labelled fictional clinic case.
7. **Labs & Applications** — bounded demonstrators, synthetic methodological work and exploratory application contexts.
8. **About** — purpose, scope and governance.
9. **Contact** — only a real, monitored contact route with proportionate privacy information.

Systems Thinking is transversal, not a separate first-release destination. Learning is the book-reading destination, not a course platform or Community portal. Do not expose Community as a top-level destination or publish empty/placeholder pages. Contact remains a planned first-release destination; its page content and live communication channel are prepared when the domain-associated account is available. Do not publish provisional contact details or a non-operational form.

### 2.2 First-release sitemap

```text
/
├── Explore
├── Learning
├── Research
├── Systems Engineering
├── Transformational Intelligence
├── Value Construction
├── Labs & Applications
├── About
└── Contact
```

Systems Thinking is introduced on Home, explained in Explore and developed further in Research. It does not have a separate first-release page. Community, a community platform, events and structured participation workflows remain deferred until they exist and can be maintained.

## 3. Page roles and content briefs

### 3.1 Home

Hero → El potencial de los sistemas / The potential of systems → Cuatro conceptos que se complementan / Four complementary concepts → De las posibilidades al valor / From possibilities to value → De la exploración a la práctica / From exploration to practice → Descubre TGCV / Discover TGCV → Footer.

Ver §29.3. La cabecera mantiene las cinco rutas y el selector de idioma.

**Avoid:** generic claims such as “unlock your potential”, “revolutionise your business”, “create value through AI”, or claims of universal predictive capability.

### 3.2 Explore

**Role:** teach the central idea without requiring prior knowledge of TGCV.

A guided narrative should distinguish:
- system and system boundary;
- state and context;
- candidate transformations;
- accessibility conditions;
- transformations actually performed;
- successor states and trajectories;
- outcomes and contextual value.

Use one carefully bounded example, ideally an interactive synthetic system. Make clear what is illustrative and what is evidence.

### 3.3 Research

**Role:** provide the scientifically disciplined account.

Core pages:
- TGCV: research programme, object and scope.
- Transformation-space dynamics: concepts and current formalisation status.
- Research programme: questions, hypotheses and experimental lines.
- Evidence: claims, supporting evidence, limitations and open questions.
- Publications and working papers: versioned artefacts with status labels.

Every research page must identify whether content is canonical, a working proposal, a hypothesis, a synthetic demonstration, an empirical result or a superseded item. Link to canonical repository artefacts where possible.

### 3.4 Engineering

**Role:** show how the conceptual perspective connects with systems-engineering practice.

Content should cover:
- system-of-interest and boundary definition;
- states, interfaces and subsystems;
- dependencies and constraints;
- transformation and admissibility modelling;
- domain connectors and semantic translation;
- scenario design, verification and validation;
- comparison against conventional domain baselines.

Do not imply TGCV replaces established systems-engineering standards, methods or domain models.

### 3.5 Intelligence

**Role:** explain Transformational Intelligence as a functional capability, not as a synonym for AI.

Present the four working capabilities:
1. Reasoning over transformation spaces.
2. Navigation among accessible transformations.
3. Adaptation as states and accessible spaces change.
4. Trajectory orientation under an independently specified outcome/value model.

Show how AI may support or instantiate parts of this capability, while remaining only one possible enabling technology.

### 3.6 Labs & Simulation

**Role:** make the work inspectable through experiments, models and demonstrators.

Each item must have a visible status:
- Concept
- Design
- Synthetic prototype
- Executed
- Audited
- Empirical pilot
- Deployed

A status must not be inferred from visual polish or a successful software run. Each demonstrator page should include purpose, system boundary, assumptions, inputs, method, output, baseline, limitations, provenance and reproducibility information.

The cross-domain transformation mapping demonstrator may be presented as bounded synthetic methodological evidence. It must not be presented as empirical validation, proof of causal propagation in real systems or evidence of universal applicability.

### 3.7 Application-Fit and Applied Systems

**Role:** show where the analytical perspective may be useful and how fit is assessed.

Organise content by transformation mechanism and system architecture, not only by industry.

The eight candidate cases from the Application-Fit register can be browsed as a research portfolio. The five deep-screened cases (C01, C03, C04, C05 and C08) may receive fuller pages, subject to source and evidence review.

A case page should state:
- problem context and system boundary;
- domains and subsystems involved;
- transformation mechanism;
- cross-domain coupling pattern;
- accessibility conditions and constraints;
- downstream trajectory implications;
- conventional baseline;
- what TGCV representation adds or does not add;
- evidence status and unresolved questions.

Candidate cases must be labelled as candidates. A case's presence on the website is not proof of application fit.

### 3.8 Open Playground

**Role:** provide a safe, understandable environment to inspect transformation-space behaviour.

Initial experience should be narrow and guided rather than a broad, unbounded platform. A first demonstrator could let visitors:
1. inspect a small synthetic system;
2. view candidate transformations;
3. toggle a declared condition or constraint;
4. compare accessible transformations before and after;
5. execute an admissible transformation;
6. inspect the successor state and changed possibilities;
7. trace a simple multi-domain dependency;
8. inspect assumptions and limitations.

The playground must distinguish simulation rules from empirical observations and must not imply that synthetic outcomes predict real-world behaviour.

### 3.9 Community

**Role:** invite participation in an interdisciplinary research and engineering ecosystem.

Possible elements:
- learning paths and introductory materials;
- technical documentation;
- contribution opportunities;
- calls for collaboration;
- events or seminars when they exist;
- community code of conduct and contribution principles.

Do not claim an active community, events programme or open contribution process before these exist.

### 3.10 About and governance

**Role:** establish identity, transparency and boundaries.

Explain:
- the ecosystem's purpose;
- its relationship to TGCV;
- scientific independence and evidence discipline;
- how methods, prototypes and applications are governed;
- collaboration and contact routes.

The ecosystem may develop applications around TGCV but cannot redefine scientific claims through marketing or deployment activity.

## 4. Two primary visitor journeys

### Journey A — Understand the research

`Home → Explore → Research / TGCV → Transformation-space dynamics → Evidence → Research artefacts`

Success means the visitor understands the central research question, knows what is and is not established, and can inspect the underlying work.

### Journey B — Explore a technical application

`Home → Engineering or Labs → Application-Fit case → Demonstrator → Method / baseline → Collaboration`

Success means the visitor understands a bounded system problem, sees how transformations and dependencies are represented, and can judge whether a deeper technical exploration is warranted.

Additional journeys can be developed for developers, students and institutions after initial usability testing.

## 5. Content types and metadata

Use a small number of reusable content types rather than designing every page independently.

| Content type | Required metadata |
|---|---|
| Research concept | Title, definition, scope, status, related concepts, canonical source, last reviewed |
| Research question / hypothesis | Question, hypothesis, assumptions, falsifiers, evidence status, related experiment |
| Experiment | ID, objective, system boundary, design, inputs, execution state, audit, limitations, artefacts |
| Demonstrator | Name, version, synthetic/empirical designation, capabilities, baseline, reproducibility, limitations |
| Application case | Case ID, domain(s), system boundary, mechanism, coupling pattern, candidate/qualified status, sources |
| Method / specification | Version, intended use, inputs, outputs, assumptions, constraints, status |
| Tool / component | Version, function, interfaces, dependencies, availability, documentation |
| Learning resource | Level, prerequisites, topic, format, related concepts |
| News / update | Date, change, affected artefact, status, source link |

Recommended universal metadata:
- unique identifier;
- title and short summary;
- content owner or responsible role (when defined);
- status;
- version;
- publication/review date;
- provenance/source links;
- related pages and concepts;
- scientific/evidence caveat where applicable.

## 6. Evidence and publication labels

Use explicit, text-based labels consistently. Do not rely on colour alone.

| Label | Meaning |
|---|---|
| **Concept** | Explanatory concept; not itself an empirical result |
| **Hypothesis** | Proposition to be tested |
| **Proposed** | Design or method not yet demonstrated |
| **Synthetic** | Generated or simulated data/system |
| **Executed** | A defined run completed |
| **Audited** | A specified audit was performed; scope must be named |
| **Empirical** | Data or observations from a real-world system; study design must be described |
| **Pilot** | Bounded real-world trial; not automatically generalisable |
| **Deployed** | Operating in a real environment; does not by itself establish effectiveness |
| **Open question** | Unresolved issue or evidence gap |

A label must always be accompanied by a short explanation. “Audited” must identify what was audited. “Empirical” must identify the empirical basis. “Deployed” must not be treated as “validated”.

## 7. Editorial principles and vocabulary

### Prefer
- systems and subsystems;
- transformation spaces;
- accessible transformations;
- admissibility and constraints;
- transformation-space dynamics;
- trajectories and successor states;
- cross-domain dependencies;
- systems engineering;
- modelling, simulation and experimentation;
- evidence, baselines and limitations.

### Use carefully
- intelligence (define the functional meaning);
- generative (specify what is generated);
- emergence (state the system and conditions);
- value (specify whose value, under which model and context);
- optimisation (state objective, constraints and trade-offs);
- prediction (state target, horizon and validation).

### Avoid as identity-defining language
- business transformation consultancy;
- generic AI transformation;
- guaranteed value creation;
- universal systems intelligence;
- autonomous optimisation of any system;
- “revolutionary”, “breakthrough” or “proven” without evidence.

## 8. Visual and interaction principles

The visual system should feel like a serious, contemporary systems research and engineering environment: clear, precise, exploratory and technically literate.

Recommended visual language:
- diagrams of systems, boundaries, interfaces and dependencies;
- transformation graphs and state-transition sequences;
- before/after accessible-space comparisons;
- layered architecture views;
- cross-domain propagation maps;
- timelines and trajectories;
- interactive model inspection.

Avoid stock imagery of generic business meetings, abstract glowing brains, humanoid robots used as decoration, or generic “AI network” backgrounds that do not explain the work.

Every diagram should answer a question. Every interaction should reveal a model, distinction or consequence. Motion and visual effects should never obscure evidence status or system boundaries.

Accessibility requirements:
- responsive layouts;
- keyboard-operable interactions;
- readable contrast and type;
- text alternatives for diagrams;
- reduced-motion support;
- no colour-only encoding;
- clear focus states and descriptive labels.

## 9. Release plan

### Phase 0 — Foundation and content integrity
- confirm identity language and core definitions;
- validate source links and evidence labels;
- approve navigation and page templates;
- establish visual principles and editorial workflow.

### Phase 1 — Credible minimum website
Publish:
- Home;
- Explore;
- Research / TGCV;
- Transformational Intelligence;
- Engineering;
- Labs & Simulation with one carefully bounded demonstrator;
- Application-Fit overview with clearly labelled candidate cases;
- About / governance;
- contact route.

Do not publish empty pages or imply a complete product ecosystem.

### Phase 2 — Technical depth
Add:
- detailed research and evidence pages;
- full Application-Fit case pages;
- methods and specifications;
- technical documentation;
- reproducibility artefacts;
- learning resources.

### Phase 3 — Interactive exploration
Add:
- Open Playground;
- interactive transformation-space explorer;
- cross-domain scenario;
- model and experiment comparison;
- contributor workflows.

### Phase 4 — Ecosystem growth
Add only when operationally real:
- community programmes;
- events;
- external collaborations;
- reusable tools and connectors;
- applied pilots and deployment cases.

## 10. Acceptance criteria for the web architecture

The information architecture is ready for visual design when:

1. A first-time visitor can explain in their own words what TGCV investigates.
2. A researcher can distinguish concepts, hypotheses, synthetic demonstrations and empirical evidence.
3. A systems engineer can find the modelling, architecture and experimentation material.
4. An AI practitioner can understand why Transformational Intelligence is not simply another name for AI.
5. A visitor can trace at least one example from system conditions to accessible transformations and subsequent trajectory.
6. Candidate application cases are not mistaken for validated applications.
7. Value and outcomes are not conflated with accessibility or transformation.
8. The website's structure reflects the ecosystem rather than a consultancy sales funnel.
9. Every published claim has an identifiable source and appropriate status.
10. The site can grow without requiring a redesign of its core navigation.

## 11. Decisions intentionally left open

This document does not decide:
- final ecosystem or brand name;
- logo, typography, colour palette or visual identity;
- final technology stack or CMS;
- hosting, analytics or privacy tooling;
- exact public/private split of repositories and artefacts;
- whether all candidate cases should be public;
- community platform or contribution model;
- commercial or advisory offerings;
- final copy and scientific wording for every page.

These decisions should follow the approved Web Master Brief and this information architecture, not precede them.

## 12. Relationship to the master brief

This document operationalises `TGCV_WEB_MASTER_BRIEF_v0.1.md`. If a web-design choice conflicts with the master brief's scientific boundaries or identity orientation, revise the web-design choice or raise the conflict explicitly. Do not silently reinterpret TGCV.

**Master orientation:** build a website where people can understand, inspect and explore how systems transform, how accessible transformation spaces change, and how systems engineering and transformational intelligence can help reason about those dynamics.


## 13. AWGI principles and visitor-experience requirements

This information architecture applies the transferable web principles recorded in the Web Master Brief §17. They are adapted to TGCV's research and engineering ecosystem, not copied as AFLUYA's identity or commercial model.

### 13.1 Web as active ecosystem infrastructure
The site must progressively support discovery, understanding, exploration, learning, connection and contribution. It is not merely a descriptive catalogue. Each published section should provide a useful next step and should correspond to content, resources or participation routes that actually exist.

### 13.2 Efecto Ajá as an acceptance test
A first-time visitor should be able to explain, in their own words and after a short visit (two minutes as a design target, not a scientific threshold):
- the central question TGCV investigates;
- why a system's conditions can change what it can do next;
- why this matters to systems thinking, modelling or engineering;
- where they can go next to explore the topic.

Test with people outside the project and from more than one background. Ask what they understood, what they found relevant, what remained confusing and what they would do next. Do not substitute internal approval or a satisfaction score for comprehension evidence.

### 13.3 Experience sequence
Page hierarchy and cross-links should support this sequence:
**Recognition → Insight → Understanding → Exploration → Participation.**

Recognition begins with a problem or question familiar to the visitor. Insight reveals the distinctive transformation-space perspective. Understanding explains the analytical distinctions. Exploration offers substantive content. Participation offers a real, bounded next step.

### 13.4 Value before data; participation without forced registration
Public explanatory content and available learning resources should be accessible without registration. Forms should be used only for a clear purpose, collect the minimum data necessary and explain its use. GitHub may be the canonical source for technical artefacts but must not be the only route for questions or contributions from non-technical visitors.

### 13.5 Transparent maturity and evidence
Show operational content states only when useful: Available, In development, Open to contribution, Exploratory, Deferred and Closed. Keep these separate from scientific evidence labels (Concept, Hypothesis, Synthetic, Executed, Audited, Empirical, Pilot, Deployed). A page being available does not make its claims scientifically validated.

### 13.6 Network effects without simulated community
Create pathways between related concepts, cases, methods, people and contribution opportunities. Do not imply that a community, events programme, collaboration offer or contribution workflow is active until it exists and can be maintained.

### 13.7 Progressive, maintainable growth
Publish a small coherent site before attempting the full sitemap. Add pages and functions according to visitor needs, evidence, contributions and maintenance capacity. Prefer portable, reversible and low-friction choices; no technology, domain purchase, paid service or external account is authorized by this architecture.

## 14. First-release visitor journeys and acceptance

The first release must support at least three realistic journeys:

1. **Understand:** Home → Explore → Research / TGCV → evidence and limitations.
2. **Apply the perspective:** Home → Engineering → a candidate application context → method or demonstrator (only if available).
3. **Connect or contribute:** Home / relevant content → participation information → an actual contact or proposal route.

The third journey must not end in a dead link or a promise of an unavailable process. If a contribution mechanism is not ready, offer a truthful contact route and label the status accordingly.

For the Efecto Ajá test, record whether visitors can explain the central question, distinguish accessibility from execution at a basic level, locate a relevant next step and identify uncertainties without being coached.

The first-release architecture is accepted only if it remains useful without the Playground, has no empty menu destinations, offers content before requesting personal data, and accurately labels the maturity of every featured asset.


## 15. Content implementation reference

The first-release page inventory, content specifications, reusable source-asset register, evidence controls, publication clearance and editorial gates are defined in `06_WEB/TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md`.

The content blueprint is the operational content plan under this information architecture. If a page or navigation destination cannot be populated with accurate, useful and maintainable content, omit or defer it rather than publish an empty destination.

### First-release rule

The germinal website must provide coherent journeys through Home, Explore, Research, the systems-engineering/TI identity areas, bounded Labs & Applications, About/Governance and a real contact route. It must remain useful without the future Playground, a new simulator or a community platform.

### v0.3 — 2026-11-24

- Added the first-release Content Blueprint as the operational content-planning reference.
- Clarified the rule against empty or premature navigation destinations.


## 16. Decision lock — approved Home identity and navigation (2026-11-24)

This section supersedes any incompatible navigation, audience, page-role or Efecto Ajá requirement earlier in this document. The Web Master Brief §21 is the parent decision record.

### 16.1 Primary visitor

The primary visitor is a person who researches, designs, develops or engineers systems. The experience remains understandable to adjacent audiences and interested newcomers.

### 16.2 Ecosystem identity

Transformational Intelligence (TI) is the integrative capability and conceptual axis of the ecosystem: understanding, reasoning about and orienting transformations in systems. It is a working concept/capability, not a claim of a consolidated academic discipline or generally validated capability.

Systems Thinking is the perspective for understanding systems, conditions, relations, dynamics and possibilities. Systems Engineering is the discipline for modelling, designing, developing and intervening in systems and their transformations. They are complementary foundations contributing to TI, not three equivalent departments.

Research and Labs & Applications are activity spaces: Research develops knowledge, models, methods and evidence; Labs & Applications explores experiments, demonstrators and application contexts. They interact bidirectionally.

### 16.3 First-release navigation

The planned first-release top-level navigation contains nine destinations:
1. **Explore** — conceptual entry, accessible explanation and the central software-migration example.
2. **Learning** — the complete bilingual *TRANSFORMATIONAL VALUE* book as one coherent edition, with structured reading, glossary/reference navigation and community feedback after launch.
3. **Research** — TGCV, research questions, methods, experiments, evidence and limits.
4. **Systems Engineering** — engineering practices and their relation to the TGCV research object.
5. **Transformational Intelligence** — working capability concept, functional dimensions, distinction from AI and open questions.
6. **Value Construction** — VALUE as an applied framework complementary to TGCV, its lifecycle and a clearly labelled fictional clinic case.
7. **Labs & Applications** — bounded demonstrators, synthetic methodological work and exploratory application contexts.
8. **About** — purpose, scope, governance and accurate programme context.
9. **Contact** — questions, corrections and initial conversations; page content and live channel to be prepared when the domain-associated account is available.

**Learning** is a first-release destination for the complete book; both language editions are released together, and no partial chapter release is permitted. The site and non-public preview may be prepared in parallel with book development.

**Contact** is a planned first-release destination. Its page content and live communication channel are to be developed when the domain-associated account is available. Do not publish a provisional address or a non-operational form. The fact that its implementation is pending does not remove Contact from the planned site structure.

Systems Thinking is transversal, not a separate first-release page: introduce it on Home, explain its role in Explore and develop its methods/foundations in Research. Do not retain Community as a top-level first-release destination. Do not publish empty destinations.

**Navigation consistency rule:** Value Construction must appear consistently in the top-level first-release navigation, Home's ecosystem map, Home's explicit visitor-interest routes, and the Spanish and English versions of Home Copy. Learning must appear consistently in the top-level first-release navigation and the relevant Home/section routes, and must point to the complete bilingual book experience. Its presence only in the footer or explanatory ecosystem prose does not satisfy the navigation requirement.

### 16.4 Home narrative and language · antecedente histórico

Hero → El potencial de los sistemas / The potential of systems → Cuatro conceptos que se complementan / Four complementary concepts → De las posibilidades al valor / From possibilities to value → De la exploración a la práctica / From exploration to practice → Descubre TGCV / Discover TGCV → Footer.

The first public release is Spanish and English, conceptually and editorially equivalent. Adapt naturally rather than translate literally. Home must introduce the accessible ecosystem map that distinguishes TGCV, Systems Thinking, Systems Engineering, Transformational Intelligence, Value Construction/VALUE, Labs & Applications and proposed ValueLabOS.

### 16.5 Efecto Ajá and release acceptance

Efecto Ajá is a desired quality objective, not a mandatory publication gate. Conduct an integral pre-publication review of concept, narrative, visitor journey and examples, including simulated visitor profiles. Add real visitor testing when an external group is available. Lack of external validation alone must not block publication.

Mandatory release requirements remain: coherent identity, clear message, visitor orientation, scientific credibility, accessible and responsive experience, useful content, truthful asset/evidence labels, working links and a maintainable scope. No page may imply a community, collaboration programme, lab facility, deployed application or professional Playground that does not exist.

### 16.6 Content maturity and cross-document consistency

Use **Existing**, **In development** and **Exploratory** as operational content labels where useful; keep them distinct from scientific evidence labels. The Content Blueprint remains the operational content inventory. The Home Experience defines the visitor sequence; Home Copy supplies editable language. All must conform to this decision lock.

### v0.4 — 2026-11-24
- Reconciles navigation and page roles with the approved identity architecture.
- Removes Community from first-release top-level navigation and gives Systems Thinking a transversal role.
- Makes bilingual publication explicit and Efecto Ajá non-blocking.


## 17. Explore page experience and content authority

The detailed visitor experience and bilingual copy for Explore are defined in:

- `06_WEB/archive/2026-12-04/TGCV_WEB_EXPLORE_EXPERIENCE_v0.1.md` — current content version 1.2.
- `06_WEB/archive/2026-12-04/TGCV_WEB_EXPLORE_COPY_v0.1.md` — current content version 1.1.

Explore is the conceptual deepening after Home, not a second presentation of the same discovery. Home introduces that a system's possibilities can change; Explore asks how we determine whether a candidate transformation is accessible, relative to a defined system, boundary and set of conditions. Home's numbered conceptual sequence is a reading aid, not a universal causal chain; trajectory must be visualised as the path across states and transitions, not as a discrete stage.

Its working progression is:
1. Move from the Home insight to the question of how accessibility is assessed.
2. Distinguish a candidate transformation from an accessible transformation.
3. Use the same migration transformation in two environments, with one explicit difference: the required dependency is available in A and missing in B. State that the comparison holds the same operation, stated boundary assumptions and other specified prerequisites constant, and does not imply that this dependency is the only factor in a real migration.
4. Explain that making the dependency available may change accessibility, without implying execution, success or value.
5. Keep the visible sequence **Accessibility → Execution → Outcome → Value** (Spanish: **Accesibilidad → Ejecución → Resultado → Valor**) as a persistent visual anchor. Place candidate transformation before it as the object whose accessibility is assessed; represent trajectory across states and transformations, not as another stage.
6. Open the space-of-possibilities section with the question: “¿Qué nuevas opciones aparecen cuando un sistema puede hacer algo que antes no estaba a su alcance?” / “What new options become available when a system can do something that was previously beyond its reach?”
7. Explain the space of possibilities through three visitor questions: what elements are present and what can each do; how are they related; and under what conditions can they act together. Make clear that component capabilities alone do not determine accessibility.
7. Connect Systems Thinking and Systems Engineering as complementary foundations to Transformational Intelligence as the ecosystem's integrative capability concept.

The migration example is illustrative only. It is not an existing execution, validated application, TGCV Full Chain Demo feature or C10-S result. Keep the single missing-dependency condition consistent across Home, Explore and both languages.

The Spanish and English versions must be complete and conceptually equivalent. In English, introduce “accessibility of transformations” and clarify that it refers to whether a transformation is within a system's reach under the system boundary and conditions being considered—not to digital/interface accessibility. “Outcome” remains the consistent equivalent of “resultado” in this explanatory context.

The page must preserve these distinctions:
- candidate transformation is the object assessed before accessibility; candidate does not mean accessible;
- keep the visible sequence **Accessibility → Execution → Outcome → Value** (Spanish: **Accesibilidad → Ejecución → Resultado → Valor**);
- accessibility means being within reach under specified boundaries and conditions; it does not mean execution;
- execution does not guarantee a favourable outcome;
- outcome is not equivalent to value;
- trajectory describes evolution through states and transformations and does not imply one inevitable chain or an additional universal linear stage.

The visitor-facing explanation should also make the practical implication clear: changed accessibility changes the options within reach, while deciding whether those options are useful or desirable requires additional objectives and contextual criteria. The detailed specification and copy remain working drafts, not publication clearance. Apply the non-blocking Efecto Ajá policy and all scientific, accessibility, bilingual, privacy and maintainability release checks already established in this architecture.

### v0.5 — 2026-11-24
- Adds the initial Explore experience specification and bilingual copy as working references for P02.
- Aligns the page's narrative, example, terminology and conceptual guardrails with the approved first-release identity and navigation.

### v0.6 — 2026-11-24
- Clarifies the Home-to-Explore hand-off so Explore deepens rather than repeats the Home discovery.
- Fixes the migration illustration to one missing dependency and updates the conceptual progression and terminology.


### v0.7 — 2026-11-24
- Aligns the Home visual treatment of trajectory with the Explore conceptual guardrail: trajectory spans states and transitions and is not a discrete linear stage.


### v0.8 — 2026-11-24
- Refreshes the current Explore Experience version reference after the integrated editorial reconciliation.

### v0.9 — 2026-11-24
- Incorporates the final editorial refinement of Explore: accessibility as being within reach rather than execution, practical implications of changed accessibility, and trajectory as an evolution that need not form one chain.
- Updates the current bilingual copy and experience references.

### v1.0 — 2026-11-24
- Makes the block-5 question about newly available options an explicit content requirement in Spanish and English.
- Requires the visible Accessibility → Execution → Outcome → Value sequence, with candidate transformation placed before it and trajectory represented across states and transformations.
- Updates the authoritative Explore Experience and Copy versions.


### v1.1 — 2026-11-24
- Adds the second visitor question and its concise value-oriented answer to the mandatory Home narrative, positioned immediately after the initial discovery and before the tangible example.
- Preserves the existing Explore block-5 question as the deeper conceptual development rather than replacing or duplicating its explanatory role.


## 18. Public identity decision (2026-11-24)

The website's public identity is **TGCV — Transformaciones Generativas y Construcción de Valor**. TGCV is presented as a research programme, not as an established theory.

Canonical Spanish descriptor:
*Un programa de investigación aplicada e innovación sobre cómo la ampliación de las posibilidades de transformación de los sistemas puede contribuir a la construcción de valor.*

English rendering:
**TGCV — Generative Transformations and Value Construction**.
*A programme of applied research and innovation exploring how expanding the transformations available to systems may contribute to value construction.*

Apply this consistently to page titles, first-mention descriptions, About/Research identity blocks, footer and metadata. The Spanish expansion is canonical; in English, TGCV remains the proper name rather than a mechanically re-derived acronym. Keep the scientific and public-identity layers separate.

### v1.2 — 2026-11-24
- Adds the approved public identity and bilingual naming convention to the information architecture.


## 19. Home identity placement review (2026-11-24) · antecedente histórico

The site-wide header identifies the initiative as **TGCV — Transformaciones Generativas y Construcción de Valor**. The English rendering is **TGCV — Generative Transformations and Value Construction**; TGCV remains the proper name. The full programme descriptor is used in the footer and relevant About/Research identity blocks.

The Home's first substantive message remains the approved visitor question. Do not add a long institutional introduction ahead of it. On narrow screens, the header may visually prioritise “TGCV”, provided the full name remains available accessibly.

Hero → El potencial de los sistemas / The potential of systems → Cuatro conceptos que se complementan / Four complementary concepts → De las posibilidades al valor / From possibilities to value → De la exploración a la práctica / From exploration to practice → Descubre TGCV / Discover TGCV → Footer.

“Generative” refers to transformations that can change what systems can do or access; it must not be interpreted as a reference only to generative AI, content generation or autonomous self-modification.

### v1.3 — 2026-11-24
- Specifies placement of the approved TGCV public identity in the site-wide header and footer.
- Preserves the visitor-first opening and aligns Home narrative ordering.
- Clarifies the public meaning of “Generative”.

### v1.4 — 2026-11-24
- Updates the canonical bilingual public descriptor to “applied research and innovation”.
- Preserves the existing visitor-first Home sequence and the distinction between accessibility, execution, outcome and value.


### v1.5 — 2026-11-25
- Refreshes the authoritative Explore Experience and Copy references to v0.7 and v0.6.
- Makes the single-variable illustrative contrast explicit without generalising it into a complete account of real migration feasibility.


### v1.6 — 2026-11-25
- Updates Explore Experience and Copy references to v0.8 and v0.7.
- Clarifies the visitor-facing explanation of system possibilities through elements, relationships/dependencies and operating conditions, avoiding a disconnected factor checklist.


### v1.7 — 2026-11-25
- Updates Explore Experience and Copy references to v0.9 and v0.8.
- Clarifies the distinct roles and maturity of Systems Thinking, Systems Engineering, Transformational Intelligence and TGCV.


## 20. Research page experience authority

The Research visitor experience is specified in:

- `06_WEB/archive/2026-12-04/TGCV_WEB_RESEARCH_EXPERIENCE_v0.1.md` — current content version 0.9.
- `06_WEB/archive/2026-12-04/TGCV_WEB_RESEARCH_COPY_v0.1.md` — bilingual working copy version 0.9.

Research follows Home and Explore. Home introduces the central question; Explore explains candidate transformations and accessibility under stated system boundaries and conditions; Research presents the scientific programme, current Core, research questions, methodological logic, evidence status, open questions and traceable research materials.

The page must distinguish canonical conceptual definitions, analytical representations, working proposals, synthetic methodological evidence, bounded empirical evidence and unresolved claims. The evidence snapshot must be reconciled against the then-current RMA, Evidence→Claim Matrix, traceability and source audit records before final copy or publication. A controlled source asset is not automatically cleared for public release.

The visitor experience is progressive: accessible explanation first, research architecture and questions next, methods and dated evidence status thereafter, then open questions and curated source materials. The detailed experience document is a working draft, not publication approval.

### v1.8 — 2026-11-25
- Adds the Research page experience authority and its current working specification.
- Defines Research as the scientific deepening after Home and Explore.
- Adds explicit evidence-status and public-source publication controls.


## 21. Systems Engineering page experience authority

The P04 visitor experience and bilingual copy are specified in:

- `06_WEB/archive/2026-12-04/TGCV_WEB_SYSTEMS_ENGINEERING_EXPERIENCE_v0.2.md` — current experience version 0.2.
- `06_WEB/archive/2026-12-04/TGCV_WEB_SYSTEMS_ENGINEERING_COPY_v0.2.md` — current bilingual copy version 0.2.

Systems Engineering is a concise first-release destination (P1). Its visitor question is: **How does systems engineering relate to the research object of TGCV?**

The five-movement experience moves from working with systems as wholes, through representing system structure and conditions, to design/integration/verification, an illustrative software-configuration migration, and finally the complementary TGCV research question about changes in accessible transformations.

Keep Systems Thinking, Systems Engineering, TGCV and Transformational Intelligence distinct. Do not imply that TGCV replaces systems engineering, provides a proprietary or validated engineering method, or that the illustrative migration has been executed. Bilingual copy must preserve the distinction between accessibility, execution, outcome and value.

### v1.9 — 2026-11-25
- Adds the Systems Engineering page experience and bilingual copy as current P04 authorities.
- Aligns the information architecture with the approved five-movement experience and the first-release P1 scope.


### v2.0 — 2026-11-25
- Records a superseded planned update to P04. The current files on this branch remain Systems Engineering Experience v0.1 and Copy v0.1; the earlier v0.2 references were invalid and are corrected in v2.6.


## 22. Public ecosystem architecture and Value Construction destination

The public website must make the relationship among the programme's distinct elements visible through an accessible conceptual map, introduced from Home or an immediately accessible “How the parts connect” overview and reachable from relevant pages.

The map distinguishes:
- **TGCV:** applied research and innovation programme investigating changes in systems' accessible transformations and their possible consequences.
- **Systems Thinking:** transversal perspective for understanding systems, boundaries, relationships, context and dynamics.
- **Systems Engineering:** established engineering discipline and practice for defining, modelling, designing, integrating and evaluating engineered systems.
- **Transformational Intelligence:** integrative capability concept under development, not a generally validated capability or synonym for AI.
- **Value Construction / VALUE:** applied framework for exploring opportunities and organising understanding, design, decision, action and learning. It is complementary to TGCV, not a proven derivation or an assumption that TGCV's causal hypothesis is confirmed.
- **Labs & Applications:** experimental and application spaces whose assets require explicit maturity and evidence labels.
- **ValueLabOS:** proposed enabling digital/collaborative ecosystem for applying and evolving VALUE; distinct from VALUE and from Labs & Applications.

The map must not show a single unqualified causal or operational chain. Use labelled relationships and preserve the distinction between conceptual relationship, engineering practice, applied framework, implementation support and evidence.

### 22.1 New first-release destination — Value Construction

Position **Value Construction** after Transformational Intelligence and before Labs & Applications.

**Visitor question:** How can a system explore opportunities and organise decisions, action and learning to build value?

The current Value Construction page presents VALUE as an applied framework complementary to TGCV and independently evaluable. Its six-movement visitor experience is:
1. From opportunity to value: contextual value criteria and affected actors.
2. Understand the system: context, actors, needs, capabilities, knowledge, relations, flows and constraints.
3. Explore possibilities: opportunities and alternatives as hypotheses.
4. Decide and act: separate selection, authority, execution authorisation, implementation and adoption.
5. Learn and renew: evaluate results against prior criteria and update capabilities.
6. A worked fictional case: the clinic appointment-management system, showing relevant A1–A8 artefacts and decision trail only after version and disclosure checks.

Use the methodology's current lifecycle: ALIGN as entry/alignment and governance, then SENSE, CONNECT, DESIGN, DECIDE, ACT and LEARN. The lifecycle is iterative, not a rigid waterfall. The fictional clinic case and its simulated figures/outcomes are pedagogical material, not empirical validation or evidence of real-world effectiveness.

**Core relationship:** TGCV investigates how transformations available to systems change and whether those changes may contribute to value; VALUE structures applied work to understand opportunities, design alternatives, decide, act and learn. Neither validates the other automatically.

### 22.2 Source assets and readiness

At page-development time, review:
- `05_ASSETS/Business_Translation/VALUE_METHODOLOGY_LIFECYCLE_001.md` (v0.4 at the time of this decision);
- `05_ASSETS/Business_Translation/TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md`;
- `05_ASSETS/Business_Translation/VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md`;
- current A1–A8 artefacts and supporting clinic-case coherence reviews in `05_ASSETS/Business_Translation/`.

Do not assume these versions remain current when development begins. Recheck exact filenames, versions, internal consistency and public-disclosure suitability. Do not expose internal identifiers or artefact codes in visitor-facing copy unless converted into understandable public descriptions.

### 22.3 Claim boundaries

- Do not imply that accessible transformations automatically create value.
- Do not present VALUE as scientifically validated by TGCV or as dependent on confirmation of C10.
- A VALUE application does not establish TGCV causal claims; a limitation of a TGCV hypothesis does not automatically invalidate VALUE.
- Keep opportunity, accessibility, decision, authorisation, execution, adoption, outcome and value distinct.
- Value is contextual and must specify whose value, which outcome, over what horizon and under what constraints.
- ValueLabOS is proposed, not a released product; it is not the Labs & Applications section.

### v2.1 — 2026-11-25
- Adds Value Construction as a first-release destination between Transformational Intelligence and Labs & Applications.
- Adds the public conceptual map and defines its non-linear, non-causal explanatory role.
- Records the VALUE lifecycle, clinic-case use and independent-evaluation guardrails.


### v2.2 — 2026-11-25
- Synchronises the approved first-release navigation with the new Value Construction destination and its position after Transformational Intelligence.
- Updates Home's Experience and Copy authorities to v1.5 and v1.2.
- Makes the public ecosystem map a Home-level explanatory element and preserves the distinctions among TGCV, VALUE, ValueLabOS and Labs & Applications.


### v2.3 — 2026-11-25
- Corrects the authoritative first-release navigation list to include Value Construction between Transformational Intelligence and Labs & Applications.


### v2.4 — 2026-11-25
- Adds an explicit cross-document navigation consistency rule for Value Construction, including Home's bilingual visitor routes.


## 22.4 Current Value Construction page authority

The P06 page is specified by:

- `06_WEB/archive/2026-12-04/TGCV_WEB_VALUE_CONSTRUCTION_EXPERIENCE_v0.1.md` — Experience v0.3.
- `06_WEB/archive/2026-12-04/TGCV_WEB_VALUE_CONSTRUCTION_COPY_v0.1.md` — bilingual Copy v0.3.

The page follows the opportunity/system-understanding-first narrative before introducing the VALUE lifecycle. It includes dedicated explanations of Capability of Value Construction (CCV) and the Systemic Value Index (IVS) as development objective / exploratory measurement proposal, not validated instruments; and the Value Discovery Sprint as an untested pilot-intervention design, not an available service. The fictional clinic case and its figures are simulated, not empirical results.

## 23. P05 — Transformational Intelligence experience authority

**Authoritative working references:**
- `06_WEB/archive/2026-12-04/TGCV_WEB_TRANSFORMATIONAL_INTELLIGENCE_EXPERIENCE_v0.1.md` — current Experience v0.1.
- `06_WEB/archive/2026-12-04/TGCV_WEB_TRANSFORMATIONAL_INTELLIGENCE_COPY_v0.1.md` — bilingual Copy v0.2.

P05 presents Transformational Intelligence as a developing integrative capability concept and open research hypothesis. The page distinguishes observable transformation-space dynamics, transformation handling and the capability hypothesis. Its five candidate dimensions are representation, evaluation, selection, anticipation and adaptation; these are not validated components or necessary-and-sufficient criteria.

The page must distinguish TI from AI, Systems Thinking and Systems Engineering; preserve the independence of outcomes and value; and explain the evidence progression from observing transformation-space dynamics to testing transformation-space-informed and adaptive behaviour. The software-migration example is illustrative only.

This authority supersedes earlier P05 working text that describes four dimensions or presents trajectory orientation as a settled functional component. Trajectory orientation may be discussed as a possible application context, but must not be substituted for the more carefully differentiated candidate dimensions without further conceptual decision.

### v2.5 — 2026-11-25
- Adds the P05 Transformational Intelligence Experience authority.
- Aligns P05 with the distinction among transformation-space dynamics, transformation handling and the open TI capability hypothesis.
- Replaces earlier four-dimension wording with five candidate dimensions and explicit evidence progression.


## 24. Labs & Applications page experience and copy authority

The current P07 visitor experience and bilingual working copy are:

- `06_WEB/archive/2026-12-04/TGCV_WEB_LABS_APPLICATIONS_EXPERIENCE_v0.1.md` — Experience v0.8.
- `06_WEB/archive/2026-12-04/TGCV_WEB_LABS_APPLICATIONS_COPY_v0.1.md` — bilingual Copy v0.8.

The page distinguishes existing demonstrators, proposed visitor experiences, featured and additional Application-Fit candidates, and broad Business Translation opportunity families. These are different content classes and must not be conflated. Asset maturity/availability is separate from evidence/test status.

TGCV Full Chain Demo must not be attributed specific distributable functionality until its exact package and interface have been verified together. The cross-domain mapping demonstrator remains bounded synthetic methodological evidence. In the electric-vehicle and electricity-grid demonstrator, the comparison model reused the same admissibility rule as the TGCV path and therefore was not an independent baseline. TGCV Playground, Value Explorer and ValueLabsOS Preview are proposed experiences, not available operational tools unless separately verified.

The five Business Translation families are opportunity areas, not validated markets, services or applications. Application-Fit contexts remain candidates. The invitation to discover further problems is not a formal participation or intake process. Contact remains deferred until a domain-associated account or another real, monitored communication channel is available; no provisional address, form or participation mechanism should be published.


## 25. About page experience and bilingual copy authority

The current P08 visitor experience and bilingual working copy are:

- `06_WEB/archive/2026-12-04/TGCV_WEB_ABOUT_EXPERIENCE_v0.1.md` — Experience v0.3.
- `06_WEB/archive/2026-12-04/TGCV_WEB_ABOUT_COPY_v0.1.md` — bilingual Copy v0.3.

About establishes TGCV's identity, purpose, research question, working principles, evidence discipline and transparency commitments. It must not imply a staffed institute, formal company or research centre, external scientific board, institutional affiliation, consortium, active community or formal participation programme unless independently established and authorised. It must not invent team biographies, partners, funders, endorsements or contact details.

The page is an orientation layer, not a substitute for Research's scientific account. It distinguishes bounded empirical evidence on structural interventions and bounded synthetic causal evidence on a specific value measure from open empirical identification and generalisation questions and distinguishes research questions, proposals, synthetic experiments, software prototypes, exploratory contexts and validated results. Contact remains conditional on a real, monitored route.

### v2.6 — 2026-11-25
- Replaces the obsolete six-destination / Community navigation draft with the approved eight-destination first-release navigation.
- Synchronises Explore, Research, Systems Engineering and Transformational Intelligence page references with the files actually present on the branch, correcting invalid Systems Engineering v0.2 references; current Experience and Copy files are v0.1.
- Adds current Value Construction and Labs & Applications page authorities and their bilingual Copy references.
- Records the distinct status of CCV, IVS and Value Discovery Sprint, and the demonstrator, application-fit, availability and evidence boundaries for Labs & Applications.
- Synchronises page-document dependencies to Information Architecture v2.6.


### v2.7 — 2026-11-25
- Updates the P07 Experience and Copy authorities to v0.5 and v0.4.
- Establishes TGCV Full Chain Demo as the public name for the existing software prototype; its former internal codename is not used in current visitor-facing text.
- Requires plain-language descriptions for the cross-domain synthetic demonstrator and the electric-vehicle/electricity-grid context, without internal execution IDs, version labels or unexplained acronyms.
- Preserves the synthetic evidence boundaries and the non-independent nature of the energy/mobility comparison.


### P07 public naming alignment — 2026-11-25
- Aligns the proposed experience name to **ValueLabsOS Preview** and retains **TGCV Playground**.
- Spanish copy uses **Demostrador de cadena completa de TGCV** for the existing prototype; English copy retains **TGCV Full Chain Demo**.

### v2.8 — 2026-11-25
- Updates P04 current document references to Systems Engineering Experience/Copy v0.2 and aligns P07 naming references with Experience v0.6 and Copy v0.5. No scientific claim or publication status is changed.

### v2.9 — 2026-11-25
- Synchronises P06/P07 Copy versions and confirms that Contact remains conditional on a real, monitored public communication route.

### v3.0 — 2026-11-25
- Updates the current Content Blueprint reference to v4.1 after the P07 Spanish naming correction. Navigation and page order are unchanged.

### v3.1 — 2026-11-26
- Adds P08 About Experience v0.1 and bilingual Copy v0.1 as the current working authorities.
- Defines About's role as an identity, purpose, research-principles and transparency page, with explicit organisational and evidence boundaries.
- Synchronises P07 Experience and Copy references to v0.7.
- Preserves Contact as conditional on a real, monitored route; no publication approval is implied.

### v3.2 — 2026-11-26
- Records the user decision to defer Contact until a domain-associated account or other real, monitored communication channel is available.
- Updates About Experience and Copy to v0.2 after focused editorial review; no Contact CTA or implied participation process is permitted while the destination is deferred.

### v3.3 — 2026-11-26
- Synchronises P08 About Experience and bilingual Copy references to v0.3 after the final Spanish/English editorial consistency check.

### v3.4 — 2026-11-26
- Defers Contact from the first public-release navigation and removes it from active Home visitor routes until a domain-associated account or another real, monitored channel is available.
- Synchronises Home v1.8/v1.6, Explore v1.2/v1.1, Labs & Applications v0.8/v0.8 and Value Construction Copy v0.3 references.
- Preserves Contact as a planned future destination, not a live or placeholder route.

### v3.5 — 2026-11-26
- Restores Contact as the eighth planned first-release navigation destination and preserves its place in the sitemap.
- Clarifies that implementation of the Contact page and activation of its monitored communication channel are deferred until the domain-associated account is available; this does not remove Contact from the planned website.
- Synchronises Home Experience v1.9 and Home Copy v1.7.


## 26. Global footer — Legal & Licensing (2026-11-26)

**Decision:** use a site-wide footer with four distinct areas: TGCV identity; **Descubre TGCV / Discover TGCV**; **Legal**; and **Investigación abierta y software / Open Research & Software**. The footer complements, but does not replace, the primary navigation. It must distinguish programme identity and navigation links from site-use policies and licences governing individual research and software materials.

### 26.1 Footer information groups

The global footer uses four distinct areas in both language versions:

1. **Identidad TGCV / TGCV identity:** the TGCV logo and the concise approved programme descriptor. This area establishes identity without repeating the Home Hero or adding promotional copy.
2. **Descubre TGCV / Discover TGCV:** links only to the five primary destinations (**Explora, Investiga, Aprende, Experimenta, Conecta** / **Explore, Investigate, Learn, Experiment, Connect**). Contacto / Contact is not a separate footer destination; it is an action integrated within Conecta on both desktop and mobile. Use **Descubre TGCV**, not **Explora TGCV**, as the Spanish group label; this avoids confusion with the first navigation destination.
3. **Legal:** **Términos de uso / Terms of Use**, **Política de privacidad / Privacy Policy** and **Política de cookies / Cookie Policy**. These are separate policy documents, not content licences.
4. **Investigación abierta y software / Open Research & Software:** **Licencia de contenidos de investigación / Research Content License**, **Licencias de software / Software Licenses** and **Licencias y atribuciones de terceros / Third-Party Licenses & Attributions**. These destinations explain the licence applicable to specific assets or repositories; they do not imply that every research asset or software component is openly licensed.

### 26.1.1 Footer visual composition

**Approved visual composition:** use four areas with a restrained visual hierarchy. On desktop, arrange them as four columns and give the TGCV identity area more width than the link groups. On mobile, stack the four areas vertically in the same order. Use a subtle background distinction, generous spacing and clear, understated links. Keep the logo and descriptor identifiable without creating a second Hero. Add a subtle horizontal divider above a compact copyright/rights line. Do not add decorative icons or social links for channels that have not been established.

### 26.2 Licence allocation principles

- **Research and editorial content:** consider **Creative Commons Attribution 4.0 International (CC BY 4.0)** for original TGCV research publications, explanatory text, diagrams and other eligible content, subject to a rights and third-party-material review. CC BY must not be applied indiscriminately to software, datasets or material whose rights are not controlled.
- **Demonstrators and playground software:** choose a software licence per repository/package. **MIT License** is a candidate for a simple permissive grant. **Apache License 2.0** is an alternative where its express patent provisions and fuller terms are desired. Do not assign both to the same codebase by default; make and record an explicit choice for each repository.
- **Third-party material:** dependencies, libraries, datasets, models, images, fonts and other external assets retain their own applicable licences and attribution/redistribution conditions. Record these in a third-party notices/attributions register.
- Creative Commons licences are not a substitute for software licences. Terms of Use do not override or silently replace the licence attached to a specific asset.

### 26.3 Publication and governance conditions

The footer may reserve the planned destinations before their documents are ready, but must not present draft policies or candidate licences as effective. A licence becomes operative only when explicitly adopted and attached to the relevant repository, package or content asset, with its notice and required attribution files in place. Legal policies must be reviewed against the real operating website and applicable requirements before publication. No licence choice or legal text is approved by this architecture decision alone.


### v3.6 — 2026-11-26
- Adds the global Legal & Licensing footer structure, separating site-use policies, research-content licensing, software licences and third-party attributions.
- Records CC BY 4.0, MIT and Apache 2.0 as candidate options only; no licence or legal policy is adopted or approved by this planning update.
- Defines asset-level rights checks and publication gates, preserving Contact as a planned footer destination without implying a live channel.


## 27. Learning — complete bilingual book destination (2026-12-01)

**Decision:** add **Learning** as a first-class first-release destination, placed immediately after Explore. Learning is the public reading and knowledge-navigation experience for the complete *TRANSFORMATIONAL VALUE* book in Spanish and English.

**Publication rule:** the complete book is the publication unit. Both complete language editions are released together as one coherent edition. Chapters may be drafted, reviewed and marked internally ready individually, but no partial chapter or batch is published publicly. Website architecture, navigation, templates, metadata, publishing pipeline, accessibility, responsive behaviour and non-public preview may be prepared in parallel.

**Experience specification:** `06_WEB/archive/2026-12-04/TGCV_WEB_LEARNING_EXPERIENCE_v0.1.md` defines the reader experience and its testable requirements; `06_WEB/archive/2026-12-04/TGCV_WEB_LEARNING_PUBLISHING_CONTRACT_v0.1.md` defines source-to-publication traceability and whole-book release controls.

**Experience requirements:** persistent hierarchical book navigation; responsive/mobile navigation; readable chapter and section pages; previous/next navigation; contextual table of contents; glossary and references; stable URLs; Spanish/English edition switching; visible edition/version/update information; accessible diagrams and semantic structure; and a visible route for community feedback after launch.

Learning is not a course platform, academy or Community portal. Community participation is an invitation to improve the published work, not a claim that an organised community already exists. This navigation decision authorises planning only, not production implementation or public release.

### v3.7 — 2026-12-01
- Adds Learning as the ninth first-release navigation destination after Explore.
- Defines the complete bilingual book as the sole initial publication unit and prohibits partial public chapter releases.
- Adds the book-reading experience requirements and permits parallel non-public website preparation.

### v3.8 — 2026-12-01
- Adds the Learning Experience specification as the detailed reader-experience document for the Learning destination.


## 28. Learning publishing and release contract (2026-12-01)

The reader experience is governed by `06_WEB/archive/2026-12-04/TGCV_WEB_LEARNING_EXPERIENCE_v0.1.md`. Its content-source, private-preview, whole-book validation, bilingual manifest, atomic deployment and rollback requirements are specified in `06_WEB/archive/2026-12-04/TGCV_WEB_LEARNING_PUBLISHING_CONTRACT_v0.1.md`. Both documents are framework-neutral. The publishing contract does not authorise production implementation or public release.

### v3.9 — 2026-12-01
- Adds the Learning Publishing and Release Contract as the detailed source-to-publication and whole-book release authority.

---

## 29. Superseding information architecture — five action-oriented destinations (2026-12-02)

**Decision status:** USER-DIRECTED WORKING ARCHITECTURE — CURRENT AUTHORITY  
**Scope:** Navigation, page hierarchy, visitor journeys, page templates and content routing.  
**Authority boundary:** This changes the website architecture only. It does not change TGCV scientific governance, research status, evidence, execution authorization, asset rights or publication permissions.

### 29.1 Five-action navigation

Replace the previous multi-destination navigation with five distinct visitor actions. Do not retain the old menu as a parallel primary navigation.

| Spanish | English | Visitor intention |
|---|---|---|
| **Explora** | **Explore** | Discover the central idea and understand the TGCV proposition |
| **Investiga** | **Investigate** | Examine the research programme, methods, evidence and open questions |
| **Aprende ▾** | **Learn ▾** | Build knowledge through foundations, the book/guides and ongoing reading |
| **Experimenta** | **Experiment** | Inspect demonstrators, playgrounds and laboratories; explore application contexts |
| **Conecta** | **Connect** | Find ways to contribute, join programme activities and contact TGCV |

The Learn menu item opens its landing page. Its dropdown exposes three in-page destinations: Fundamentos / Foundations, Cursos y guías / Courses & Guides, and Lecturas / Readings. The three sections are also visible on the Learn landing page. The reading area uses a blog-style chronological format. Its final label (Lecturas, Publicaciones or Blog / Readings, Publications or Blog) remains an editorial decision for the copy pass.

### 29.2 Page-template system

- **One Astro project, two presentation families:** the public site is to be implemented as one Astro project, not as two separate websites. A single shared TGCV design system governs both families. The official Astro project generator provides the structural base for Home and the five concise action-oriented discovery pages (Explora, Investiga, Aprende, Experimenta and Conecta); select its documented `minimal` starter from `create-astro@5.3.3`. TGCV-specific layouts and reusable components provide the visitor-facing presentation and visual language.
- **Starlight pages:** integrate Starlight into the same Astro project for long-form detail pages covering concepts, research topics, guides, publications and laboratory usage instructions. Their content can be maintained as Markdown and rendered through Starlight.
- **AstroWind status:** AstroWind is not the selected template, runtime dependency or source of the site's design system. Its components or patterns may be inspected selectively as external references, but the project must not inherit its complete template, configuration layer or dependency set.
- **Shared identity:** discovery and Starlight pages must share the TGCV identity, typography, colour tokens, navigation conventions, spacing principles and footer treatment so visitors experience one coherent website.
- **Verified baseline:** `astro@7.4.14`, `@astrojs/starlight@0.43.2`, peer ranges `astro ^7.2.10` and `@astrojs/markdown-remark ^7.3.0`, and local Node.js `v22.23.5` (generator minimum `>=22.23.4`). Pin the generator and use no-install/no-git scaffolding in the existing worktree after reviewing the directory and command. Test the actual integration/build after installation. Build reusable TGCV components where needed; do not assume every Experience element requires bespoke code.

This is an information/content architecture decision. It does not itself authorise implementation, public release or any interaction beyond what is specified here.

### 29.3 Home — short executive entry point

[Home Copy 2.18](TGCV_WEB_HOME_COPY_v0.1.md) · [Home Experience 3.64](TGCV_WEB_HOME_EXPERIENCE_v0.1.md)

**Role:** identify TGCV quickly, establish why the programme exists, introduce its ecosystem and route visitors into the five actions.

**Working tagline for bilingual copy development (not final approved copy; not displayed as an independent Hero message):**
- ES: *Comprender cómo cambian las posibilidades de los sistemas y qué valor pueden abrir.*
- EN: *Understanding how systems' possibilities change—and what value they may open.*

**Secuencia interna**

Hero → El potencial de los sistemas / The potential of systems → Cuatro conceptos que se complementan / Four complementary concepts → De las posibilidades al valor / From possibilities to value → De la exploración a la práctica / From exploration to practice → Descubre TGCV / Discover TGCV → Footer.

Conservar el acceso común a Aprende después de las cuatro tarjetas. Las cinco invitaciones mantienen el orden y la jerarquía de la navegación. No crear destinos nuevos ni duplicar Contacto en el pie.

### 29.3.1 Playground

La guía compara situaciones, los nueve casos permiten examinar estimaciones y seis contrastes, y la exploración libre interpreta condiciones sin asignar efectos. Los tres bloques muestran la intervención, sus consecuencias y el proceso. El estado pendiente se distingue del cero y de un permiso sin verificar. La lista de etapas informa sin aceptar pulsaciones. Se preservan los límites del experimento sintético.

El experimento Direct ZT conserva sus límites de sistema, condiciones y supuestos. Solo cambia el permiso sobre una oportunidad existente. No presentar el efecto sintético como ejecución, predicción material o validación empírica. Los controles libres no autorizan nuevos cálculos experimentales ni afirmaciones causales generales.

### 29.3.2 Hero en móvil

Imagen del río y texto en una columna, con las dos acciones accesibles. Se preserva la identidad localizada en la cabecera.

### 29.4 Explora / Explore

**Role:** create curiosity and explain the core idea at a glance, without requiring prior knowledge.

- Use a concise TGCV discovery page on the minimal Astro foundation, with a small number of high-value questions, concepts and messages distilled from the former Explore Experience and Copy.
- Keep scrolling short. Prioritise the system, candidate versus accessible transformations, conditions that change accessibility, and the distinction between accessibility, execution, outcome and value.
- Use the existing software-migration illustration only as a bounded explanatory example, not as an empirical case.
- End with a clear “Aprende más” / “Learn more” or “Descubre más” / “Discover more” action.
- The action opens an Starlight detail page or a small set of related Starlight pages with the full conceptual explanation, diagrams and Markdown-managed content.

### 29.5 Investiga / Investigate

DEC-WEB-PT1.3-DESIGN-001 conserva tres bloques de cierre, Aprende, Experimenta y Conecta. Las dos funciones de navegación de IA 8.12 permanecen diferenciadas. Las invitaciones de métodos y evidencia expresan la profundización científica. Conecta puede conducir a la guía de contribución si existe un destino autorizado. Dirección debe confirmar la correspondencia exacta, rótulos y ubicación antes de modificar el cierre. Verificar los destinos ES/EN antes de activar enlaces. Los avisos temporales no forman parte del manuscrito.

**Role:** make the research programme, evidence discipline and open questions visible, then invite meaningful participation.

- Use a concise TGCV discovery page on the minimal Astro foundation, governed by the approved [Copy](TGCV_WEB_INVESTIGATE_COPY_v1.0.md) and [Experience](TGCV_WEB_INVESTIGATE_EXPERIENCE_v1.0.md).
- Surface the research question, method, selected evidence, limitations and most important open questions. Do not reproduce the full evidence catalogue on the landing page.
- A primary “Investiga más” / “Explore the research” action opens detailed Starlight research pages for longer Markdown content, evidence summaries, methods and publications.
- A distinct second action, “Participa en la investigación” / “Contribute to the research”, opens an Starlight contribution-guide page explaining genuinely open research areas, questions and evidence gaps, useful contribution types, expected standards and how to propose or submit work.
- Maintain the guide against the current research state. Do not present resolved questions as open or imply a formal community/contribution process is operational before the route and review process exist.

### 29.6 Aprende / Learn

**Role:** provide an accessible knowledge path from core concepts to deeper study and continuing publications.

The landing page has three sections:

**A. Fundamentos / Foundations**

Introduce four complementary perspectives, disciplines or concepts in TGCV context:
1. Pensamiento sistémico / Systems Thinking.
2. Ingeniería de sistemas / Systems Engineering.
3. Inteligencia transformacional / Transformational Intelligence.
4. Construcción de valor / Value Construction.

Present them as a four-part route or four clear blocks. Explain their distinct roles: perspective, established discipline, developing capability concept and complementary applied framework. Do not imply that Value Construction is a proven derivation of TGCV or that Transformational Intelligence is a validated discipline. “Aprende más” / “Learn more” opens Starlight detail pages with the full concepts.

**B. Cursos y guías / Courses & Guides**

The initial resource is the didactic book **Valor Transformacional** (English edition: **Transformational Value**). Include its title and a concise introduction. “Lee más” / “Read more” opens the complete book in its Starlight reading experience. Reuse the existing Learning publishing contract for source traceability, bilingual completeness, accessibility and whole-book release controls. Release the complete Spanish and English editions together; do not publish partial chapters as a public book.

**C. Lecturas / Readings**

A continuing editorial stream for explanatory articles, exploration, updates and publications. The destination is a blog-style reading page with dated entries, topics and links to longer Starlight articles or original publications. Final public label remains OPEN.

### 29.7 Experimenta / Experiment

**Role:** let visitors inspect practical work and explore where the perspective may be useful.

The landing page contains two sections:

**A. Laboratorios / Labs**

Use Astro island components/cards for demonstrators, playgrounds and prototypes. Each item includes:
- approved public name, preserved exactly in both languages;
- concise description of purpose and what can be inspected or tried;
- explicit maturity/availability status;
- “Guía de uso” / “User guide” action opening an Starlight usage page;
- assumptions, limits and provenance appropriate to its maturity.

Reuse compatible material, including TGCV Full Chain Demo, TGCV Cross Domain Demo, TGCV Playground, Value Explorer and ValueLabOS Preview. Do not imply a proposed experience is an operational tool. Preserve the distinction between an existing prototype, a synthetic demonstrator, a proposal and an available interactive playground. Keep EV–Grid as recognised domain terminology. Do not expose internal codenames.

**B. Aplicaciones / Applications**

Briefly present contexts currently being explored, additional contexts worth investigating, and broader system domains in which visitors may discover potential opportunities. Clearly distinguish active demonstrators, exploratory Application-Fit contexts and broad opportunity areas. Presence on the page is not evidence of fit, effectiveness or value creation. Invite visitors to identify other problems worth exploring without implying that this invitation is already a formal intake or assessment service.

### 29.8 Conecta / Connect

**Role:** make routes for joining or contributing to the programme clear and provide a direct way to write to TGCV.

Present the ways to participate or contribute first (including the research contribution guide linked from Investiga), followed by the contact action and form at the end of the page. Contact is an integrated action within Conecta, not a separate top-level destination or footer link. Keep the form visually and semantically part of the Conecta experience in both desktop and mobile layouts.

The form is part of the target architecture, not permission to publish a non-operational form. Before activation, establish a real monitored destination, processing responsibilities, privacy information, secure handling and a functioning submission/response process. Do not fabricate an address, backend or active community. Participation language must not imply a staffed institute, established membership scheme or events programme unless these exist.

Do not add a separate **Contact / Contacto** destination to the global footer or primary navigation. Visitors reach the contact action within Conecta, where the form appears at the end of the page after the participation and collaboration information.

The [participation ecosystem strategy](TGCV_WEB_PARTICIPATION_ECOSYSTEM_v0.1.md) defines three approaches and five potential complementary capabilities. Connect presents the interactive ecosystem immediately after its Hero; all three approaches relate to the four collaboration areas. The localized Starlight Guides group includes /library/guides/participation-ecosystem/ and /library/guides/contribution/ (English /en/ equivalents). Each approach and node links to a stable detail anchor. See [Conecta Experience v0.3](TGCV_WEB_CONECTA_EXPERIENCE_v0.3.md). These are candidate destinations pending integrated acceptance; contact activation gates remain unchanged.

### 29.9 Bilingual and terminology rules

- Maintain equivalent information architecture in Spanish and English, with navigation verbs adapted naturally to each language.
- On Spanish pages, use Spanish concept names in visitor-facing explanatory copy: **pensamiento sistémico**, **ingeniería de sistemas**, **inteligencia transformacional** and **construcción de valor**. English names may appear only where needed as references, not as unexplained substitutes.
- Preserve approved proper names exactly in both languages, including **TGCV Full Chain Demo**, **TGCV Cross Domain Demo**, **TGCV Playground**, **Value Explorer**, **ValueLabOS Preview**, **ValueLabOS**, **VALUE**, **Value Discovery Sprint** and **EV–Grid**.
- Do not expose internal project, experiment, workflow or evaluator identifiers in visitor-facing content unless expressly approved.
- Keep the distinctions among TGCV, Systems Thinking, Systems Engineering, Transformational Intelligence, VALUE and ValueLabOS. Shorter navigation does not collapse them into one category.

### 29.10 Reuse, archive and transition

The former page specifications and bilingual copy are reusable source material, not current navigation authority. Preserve the previous page-level Experience and Copy documents as frozen snapshots in:

**06_WEB/archive/2026-12-02_pre-five-menu-architecture/**

The archive index identifies original paths and blob identities. Copies preserve the former Home, Explore, Research, Systems Engineering, Transformational Intelligence, Value Construction, Labs & Applications, Learning and About specifications/copy. Do not delete the originals or rewrite their historical content as part of this transition.

The evidence portfolio and individual evidence notes remain supporting research assets; they are not obsolete pages and should be reused selectively in Investiga and its Starlight detail pages. The Learning Publishing Contract also remains a reusable publishing-control artifact, not a visitor-facing page to be discarded.

New active page-specific Experience and bilingual Copy specifications should be derived from this Section 29, reusing compatible archived content and preserving scientific, naming, evidence, legal and publication constraints. Do not bulk-convert old pages without editorial reconciliation.



### v4.1 — 2026-12-03
- Specifies the intended visitor sequence for the Home playground preview based on the bounded synthetic Direct ZT causal demonstration.
- Adds requirements for baseline observation, visible intervention, before/after accessibility comparison and interpretation within synthetic scope.
- Preserves the distinction between accessibility, execution, outcome and value, and leaves the exact interaction model open pending fidelity checks.

### 29.11 Supersession and next design work

Section 29 supersedes Sections 0–28 only where they define a conflicting primary navigation, sitemap, page role, page hierarchy, visitor journey or page-template allocation. Prior content, research constraints, evidence labels, naming rules, Legal & Licensing structure, Learning book controls and other compatible decisions remain available for reuse.

Next design and implementation-preparation sequence:
1. verify the current official Astro CLI starter options, Astro release and Node.js requirements;
2. confirm Astro–Starlight version compatibility and the integration approach within one Astro project;
3. map the approved Home Experience and five concise landing pages to reusable TGCV components on the minimal Astro foundation; consult AstroWind only where an individual component or pattern offers a demonstrable advantage;
4. derive the Starlight detail-page inventory from this architecture;
5. define the Learn landing page and its three content streams;
6. define Experimenta's laboratory islands, usage-guide destinations and application overview;
7. define Conecta's participation routes, contribution guide and contact-form publication gate;
8. reconcile the global footer, shared design system and bilingual routes across both presentation families within the single Astro project.

### v4.0 — 2026-12-02
- Replaces the previous multi-destination navigation with five action-oriented destinations: Explora, Investiga, Aprende, Experimenta and Conecta (Explore, Investigate, Learn, Experiment and Connect).
- Defines a shorter executive Home, concise Astrowind entry pages and Starlight long-form detail pages.
- Defines the three Learn sections, two Experiment sections and Connect participation/contact experience.
- Preserves previous page specifications and copy as frozen snapshots in a dedicated archive folder.
- Carries forward scientific, evidence, naming, publication, Contact and Legal & Licensing constraints; no scientific or asset-publication status is changed.


### v4.3 — 2026-12-03
- Defines the Home Hero hierarchy: question, headline, supporting explanation and primary action; the working tagline is not a fourth independent Hero message.
- Aligns the seven Home blocks with the visual treatment in Home Experience v2.4: concept cards, a prominent but readiness-gated synthetic experiment preview, compact opportunity cards and five destination invitations.
- Preserves Home Copy v2.14 wording and all scientific, synthetic-scope and publication-readiness constraints.
- No scientific status, execution authorization or publication readiness is changed.


### v4.4 — 2026-12-03
- Aligns the Home specification reference to Experience v2.5 and specifies the TGCV logo as the sole brand identifier in the bilingual Hero, without a repeated expanded-name text line.


### v4.5 — 2026-12-03
- Aligns the Home Experience reference to v2.6 and specifies the restrained editorial presentation of the three-paragraph Why TGCV section, without changing its approved copy.


### v4.6 — 2026-12-03
- Aligns the Home Experience reference to v2.7 and specifies a guided interaction around the experiment's predefined intervention, without open-ended parameter or scenario exploration.


### v4.7 — 2026-12-03
- Records the approved Home opportunity-area presentation: five independent cards with equal visual weight, no higher-level grouping or implied taxonomy, and a concise non-exclusivity/overlap clarification.
- This is a presentation and editorial-scope decision only; it does not establish an application-domain taxonomy or change evidence, Application-Fit or publication status.


### v4.8 — 2026-12-03
- Synchronises the active Home Experience reference to v3.0.
- Names the five-destination Home invitation block **Descubre TGCV / Discover TGCV**, distinguishing its section heading from the **Explora / Explore** navigation destination.
- Records equal visual weight and the restrained responsive layout for the five invitations.


### v5.0 — 2026-12-03
- Adopts a four-area global footer: TGCV identity; **Descubre TGCV / Discover TGCV**; Legal; and **Investigación abierta y software / Open Research & Software**.
- Defines the Home's three-moment narrative arc—Discover, Understand and Explore possibilities—as a coherent editorial/visual progression without imposing a linear visitor funnel.
- Distinguishes the footer's **Descubre TGCV** label from the **Explora** primary navigation destination.
- Defines a wider identity column plus three link areas on desktop, stacked areas on mobile, and a restrained visual treatment without decorative icons or unestablished social links.
- Preserves all existing legal-policy, licence-adoption, third-party-rights and monitored-Contact publication gates.



### v5.1 — 2026-12-03
- Synchronises the active Home Experience reference to v3.2.
- Extends the page-template decision: Astrowind is the common base for Home and the five concise landing pages; Starlight serves long-form detail pages.
- Requires shared TGCV identity and visual conventions across both template families, with implementation based on inspection and adaptation of existing components rather than unnecessary bespoke rebuilding.
- Records progressive visual revelation as the preferred synthetic-demonstrator direction, with a proportional-complexity guardrail and a static sequence as an acceptable fallback.
- Reorders the next design work: close desktop composition, review mobile reflow, then map the Experience to actual template components. No implementation or demonstrator availability is implied.


### v5.2 — 2026-12-03
- Synchronises the active Home Experience reference to v3.3.
- Closes the desktop composition for the five Home opportunity areas: balanced 3 + 2 layout, equal visual weight, soft background and moderate contrast, no icons/illustrations or individual CTAs, and naturally balanced rather than forced-identical card heights.
- Retains the five independent exploratory areas, non-exclusivity clarification and all evidence/application-fit boundaries. The synthetic demonstrator's guided, predefined intervention and readiness/fidelity requirements remain unchanged.


### v5.3 — 2026-12-03
- Synchronises the active Home Experience reference to v3.4.
- Closes the desktop composition of the **Descubre TGCV / Discover TGCV** invitation block: five equal-weight destinations in a balanced 3 + 2 layout, second row centred, editorial low-chrome treatment, emphasized names, concise descriptions and discreet text links.
- Specifies generous separation from the primary navigation, no prominent bordered cards/icons/illustrations/button-like CTAs, and single-column mobile reflow. No implementation is implied.


### v5.4 — 2026-12-03
- Closes the global footer visual composition: four desktop columns with a wider identity area, vertically stacked on mobile in the same order, restrained styling, subtle background distinction, generous spacing and understated links.
- Adds a subtle divider and compact copyright/rights line while preserving the footer's role as a shared utility/identity close, not a second Hero.
- Reaffirms that planned Legal & Licensing destinations and Contact must not be presented as live until their documents, rights decisions and monitored channel are genuinely ready.


### v5.5 — 2026-12-03
- Standardises the detail-page framework name as **Starlight** throughout the active information architecture, including the current architecture summary and page-system references.

### v5.6 — 2026-12-03
- Establishes one Astro project with a single shared TGCV design system and two integrated presentation families: AstroWind for discovery pages and Starlight for in-depth pages.
- Explicitly rules out treating AstroWind and Starlight as separate websites, identities or independently maintained front ends.
- Extends the shared design-system requirement to identity, typography, colour tokens, navigation/routes, spacing, responsive behaviour, accessibility conventions, reusable components and the global footer. This is an architectural direction, not implementation authorisation.


### v5.7 — 2026-12-03
- Records the approved centred, single-column mobile Hero while retaining the left-aligned desktop composition.
- Preserves the bilingual copy and hierarchy and explicitly prioritises legibility over forcing the full Hero into the first viewport.
- Clarifies that this is a responsive design decision, not an implementation claim.


### v5.8 — 2026-12-03
- Records the proposed bilingual framing question for the Why TGCV block and its mobile presentation for review.


### v5.9 — 2026-12-03
- Selects the simpler Home variant without the added framing question: the existing section label is followed directly by the original three-paragraph copy.
- Confirms the centred, single-column mobile composition for the section label and three paragraphs, retaining the first paragraph's emphasis.
- Keeps the desktop block left-aligned and editorial; no implementation is implied.


### v6.0 — 2026-12-03
- Approves the single-column mobile composition for the four Home concept cards, retaining equal visual weight, left-aligned titles/descriptions and no icons or carousel.
- Records the four descriptive categories as distinctions of conceptual nature, not as a hierarchy.
- Updates the active Home Experience reference to v3.11; no implementation is implied.


### 29.3.3 Home synthetic experiment — approved mobile composition

The mobile presentation uses the four-stage visitor sequence from §29.3.1 as a single vertical flow, with one stage per row and no horizontal scrolling. The baseline and resulting accessibility states must be visible simultaneously within the mobile reading flow, using clearly labelled **Before** and **After** states stacked vertically rather than compressed side-by-side cards. Keep the single predefined intervention visible as the link between the two states. Do not rely on animation, colour alone or a hidden toggle to communicate the comparison. Use only transformations, distinctions and results supported by the completed experiment; do not invent example transformations, values, outcomes or state changes. The final interpretation must preserve the distinction between accessibility, execution, favourable outcomes and value creation. This is an approved responsive design direction only; it does not imply implementation, experimental completion or publication readiness.

### 29.3.4 Home opportunity areas — approved mobile composition

Stack the five opportunity-area blocks in one column, one per row. Place a fine, low-contrast horizontal rule above each block, including the first, and use generous but controlled vertical spacing. Do not use individual card borders, background panels, icons, illustrations or buttons. Align titles and descriptions to the left. Place the non-exclusivity clarification beneath the fifth block as a quieter, visually separate note. This is the mobile reflow of the same editorial treatment used on desktop; only the layout changes. It is an approved responsive design direction, not evidence of implementation.

### 29.3.5 Home destination invitations — approved desktop and mobile composition

On desktop, arrange the five **Descubre TGCV / Discover TGCV** invitations in a balanced 3 + 2 layout, with the second row centred and all destinations at equal visual weight. Use an editorial, low-chrome treatment with emphasized names, concise approved descriptions and discreet text links. The calls to action must be text links, not buttons or button-like controls: no filled, bordered or otherwise button-styled treatment. Do not add icons or illustrations.

On mobile, stack the five invitations in one column and separate them with vertical whitespace only: do not add horizontal rules, card surfaces, individual backgrounds, borders or shadows. Emphasise each destination name, place its concise approved description beneath it, and present the call to action as the same discreet text link used on desktop. Keep all five destinations at equal visual weight. This treatment is intentionally distinct from the fine-rule opportunity-area blocks: these are navigable invitations, not a second taxonomy or menu. Preserve the approved bilingual copy and link labels in Home Experience §5.6. The text-link-only CTA rule is common to both breakpoints; only the layout changes. This is an approved visual/responsive direction only; it does not imply implementation.

### v6.1 — 2026-12-03
- Approves the mobile Home synthetic-demonstrator composition: four stages in one vertical column, with a simultaneous Before/After comparison stacked within the reading flow.
- Keeps the predefined intervention visible and prohibits unsupported or invented experimental details.
- Preserves the distinction between accessibility, execution, outcomes and value; no implementation or publication readiness is implied.

### v6.2 — 2026-12-03
- Establishes the Home's restrained visual language: open editorial text blocks, soft borderless concept surfaces, a subtly differentiated synthetic-demonstrator surface and fine-rule opportunity-area blocks.
- Approves the five opportunity areas as equal-weight editorial blocks with fine, low-contrast rules on desktop and a single-column mobile reflow using the same treatment.
- Updates the active Home Experience reference to v3.13 and parent reference to Web Master Brief v2.9; no implementation or publication readiness is implied.

### v6.3 — 2026-12-03
- Approves the mobile presentation of the five **Descubre TGCV / Discover TGCV** invitations as a single column separated by whitespace only, without rules or card-like containers.
- Specifies discreet text-link CTAs rather than buttons, equal visual weight and a visual treatment distinct from the opportunity-area blocks.
- Updates the active Home Experience reference to v3.14 and parent reference to Web Master Brief v3.0; no implementation is implied.


### v6.4 — 2026-12-03
- Extends the approved text-link-only CTA treatment for **Descubre TGCV / Discover TGCV** to both desktop and mobile; buttons and button-like controls are excluded at both breakpoints.
- Retains the desktop 3 + 2 layout and mobile single-column whitespace-separated layout, with equal visual weight and no card-like containers.
- Updates active references to Home Experience v3.15 and Web Master Brief v3.1; no implementation is implied.

### v6.5 — 2026-12-03
- Integrates Contacto / Contact as an action within Conecta / Connect on both desktop and mobile; removes the separate Contact link from the global footer and keeps the five primary destinations unchanged.
- Places the contact form at the end of Conecta, after participation and collaboration information, subject to a monitored destination, processing responsibilities, privacy, security and response-process readiness.
- Updates active references to Home Experience v3.16, Content Blueprint v7.6 and Web Master Brief v3.2; no implementation is implied.


### v6.6 — 2026-12-03
- Reconciles the active bilingual Home copy with the approved experience: **Descubre TGCV / Discover TGCV** is the heading for the five destination invitations in both languages.
- Confirms that the Home footer has no standalone Contacto / Contact item; the contact action remains integrated within Conecta / Connect and its form remains subject to operational-readiness gates.
- Clarifies the four-concept visual treatment: one very soft, lightly tinted neutral surface distinct from the white/page background, without white card fills, borders, pronounced shadows or icons; the same surface is used on desktop and mobile.
- Synchronises active references to Home Experience v3.17, Home Copy v2.14, Content Blueprint v7.7 and Web Master Brief v3.3. No implementation is implied.


### 29.3.6 Home calls to action — page-wide visual rule (2026-12-03)

Every call to action on Home outside the two approved Hero actions must be presented as a **text link**, never as a button or button-like control. This rule applies across the entire page, including the Hero primary action, the link from the four-concept section and all five **Descubre TGCV / Discover TGCV** destination invitations. Use a restrained, consistent link colour that distinguishes the CTA from ordinary body text while retaining the understated editorial style approved for Home. Do not use filled backgrounds, borders, shadows, pill shapes or button-like containers. Apply the same treatment on desktop and mobile; only layout and reflow may change. The opportunity-area blocks do not have individual CTAs, but any future CTA added to Home is covered by this rule. Preserve the approved bilingual wording in Home Copy v2.14. This is a visual specification only and does not imply implementation.

### v6.7 — 2026-12-03
- Extends the text-link-only CTA treatment from **Descubre TGCV / Discover TGCV** to every call to action across Home, including the Hero and four-concept section.
- Specifies a restrained, consistent link colour that distinguishes CTAs from body text, without button fills, borders, shadows, pill shapes or button-like containers.
- Applies the same CTA treatment on desktop and mobile and preserves Home Copy v2.14 unchanged.
- Synchronises active references to Home Experience v3.18, Content Blueprint v7.8 and Web Master Brief v3.4. No implementation is implied.


### 29.3.3 Home Hero — two-colour TGCV identity relationship (2026-12-03)

The TGCV wordmark is intended to use two distinct brand colours, one assigned to **TG** and one to **CV**. The Home Hero headline reflects the same semantic pairing: **“Abre nuevas posibilidades.”** takes the **TG** colour and **“Construye valor.”** takes the **CV** colour. In English, apply the equivalent mapping to **“Unlock new possibilities.”** (**TG**) and **“Build value.”** (**CV**). Keep both headline statements at the same typographic scale and weight; the colour mapping expresses correspondence with the two parts of the wordmark, not a difference in importance. The exact hues, contrast values and broader colour applications remain open for the later shared TGCV visual-identity/look-and-feel definition. This is a design direction only: it does not alter approved bilingual copy, select a final palette or imply implementation.

### v6.8 — 2026-12-03
- Records the two-colour TGCV wordmark direction and its corresponding two-colour treatment for the two Hero headline statements, in both languages.
- Keeps the two headline statements typographically equal and leaves exact hues and wider palette decisions open.
- Synchronises active references to Home Experience v3.19, Content Blueprint v7.9 and Web Master Brief v3.5. No implementation is implied.


### 29.3.4 Home four-concept section — concise transition (2026-12-03)

The **Cuatro conceptos que se complementan / Four complementary concepts** heading is followed immediately by the four concept groupings. Remove the introductory sentence previously placed between the heading and the groupings. The change reduces continuous prose before the synthetic experiment preview; it does not alter the four concepts, their descriptions, their distinct conceptual natures, their softly tinted shared surface or their Learn link. Apply consistently in both languages and do not imply implementation.

### v6.9 — 2026-12-03
- Updates the active Home Experience reference to v3.20 and records the removal of the introductory sentence from the four-concept section.
- Specifies that the heading leads directly into the four unchanged concept groupings in both languages.
- Synchronises active references to Content Blueprint v8.0 and Web Master Brief v3.6. No implementation is implied.


### 29.3.8 Home synthetic-demonstrator — approved desktop composition (2026-12-03)

The desktop demonstrator block begins with the existing heading and explanatory sentence in a contained upper area. The before/after comparison is the visual focus and may use nearly the full width of the main content container, clearly wider than the preceding editorial reading columns. Show **Before / Estado inicial** and **After / Nueva condición** side by side with equal visual weight; neither state is to be framed as preferable or successful. Use distinct internal surfaces for the two comparison areas inside the demonstrator's subtly differentiated principal surface. Leave generous space around the comparison to establish a clear change of pace from the conceptual sections. Do not add transition copy, a decorative divider or unsupported results. When the representation is schematic, state clearly that it is illustrative and not experimental results. This approval concerns desktop composition only; it does not select the final asset or interaction format and does not imply implementation, experiment completion or publication readiness. All existing requirements for synthetic scope, fidelity, traceability and the distinction between accessibility, execution, outcome and value remain in force.

### v7.0 — 2026-12-03
- Approves the desktop layout and visual hierarchy of the Home synthetic-demonstrator block: contained heading/explanation followed by a wide, dominant before/after comparison.
- Specifies equal emphasis and distinct internal surfaces for the two states, generous transition spacing, no added transition copy or decorative divider, and a visible schematic/non-results note when applicable.
- Synchronises active references to Home Experience v3.21, Content Blueprint v8.1 and Web Master Brief v3.7. No implementation or publication readiness is implied.


### 29.3.9 Home Hero → Why TGCV transition — approved responsive composition (2026-12-03)

Keep the transition between the Home Hero and **Why TGCV?** open and editorial. Use vertical whitespace only to mark the change of section. Do not place a horizontal rule, divider, border, background band, card, panel or decorative element between the two blocks; the separator shown in a review schematic is explicitly excluded. On desktop, the Hero and the contained Why TGCV text block remain left-aligned. On mobile, centre the complete Hero (logo, question, headline, supporting copy and primary text link) and centre the Why TGCV section label and its three paragraphs in one readable column. The Hero ends with its existing text-link CTA; after the whitespace, the Why TGCV label leads directly into the approved three paragraphs, with stronger typographic emphasis on the first. Do not add transition copy, a framing question, another subheading or another CTA. Home Copy v2.15 remains unchanged. This is a presentation decision only and does not imply implementation.

### v7.1 — 2026-12-03
- Records the approved Hero → Why TGCV transition: vertical whitespace only, with no horizontal line, divider, border, panel or decorative separator.
- Reaffirms desktop left alignment and the centred single-column mobile composition for both the Hero and Why TGCV block.
- Preserves the existing copy, paragraph order, typographic hierarchy and text-link CTA; no transition copy or implementation is implied.
- Synchronises active references to Home Experience v3.22, Content Blueprint v8.2 and Web Master Brief v3.8.

### 29.3.10 Home Why TGCV → four concepts transition — approved (2026-12-03)

The transition from **Why TGCV? / ¿Por qué TGCV?** to **Four complementary concepts / Cuatro conceptos que se complementan** uses vertical whitespace and the change to the four-concept section's shared, softly tinted neutral surface. Do not add a horizontal rule, divider, border, background band, card, panel, decorative element or transition copy. Preserve the Why TGCV responsive alignment (desktop left-aligned; mobile centred). The four-concept section follows directly with its heading and four unchanged groupings. Keep all four groupings on one shared surface, without individual card treatments or internal separator lines. Desktop uses a balanced four-column grid; mobile uses one column. Titles, descriptions and category labels remain left-aligned at both breakpoints, including mobile, despite the centred Why TGCV block immediately before them. Use typography and comfortable vertical spacing—not separator lines—to distinguish groupings. Preserve equal visual weight, order, approved copy and the Learn text-link CTA. Design specification only; implementation is not implied.


### 29.3.11 Home four concepts → synthetic demonstrator transition — approved (2026-12-03)

The transition from the four-concept section to the Home synthetic-demonstrator block is open and editorial, marked by generous but controlled vertical whitespace only. Do not add a horizontal rule, divider, border, background band, card, panel, decorative element or transition sentence. The four-concept section's shared, softly tinted surface ends with that section and does not continue into or merge with the demonstrator's separate, subtly differentiated principal surface. The demonstrator starts with its existing heading and explanatory sentence in a contained upper area, followed by the approved wide before/after comparison. Preserve equal visual weight for both states, the approved mobile vertical sequence and all requirements for schematic clarification, experimental fidelity, traceability and interpretation limits. Presentation decision only; no copy change, implementation, experiment-completion claim or publication authorisation is implied.

### v7.3 — 2026-12-03
- Records the approved transition from the four Home concepts to the synthetic demonstrator using vertical whitespace only.
- Confirms the concept surface ends before the demonstrator's separate principal surface; no divider, decorative element or transition copy is introduced.
- Preserves the existing demonstrator composition and responsive behaviour, along with all experimental-fidelity and publication-readiness constraints.
- Synchronises Home Experience v3.24, Content Blueprint v8.4 and Web Master Brief v4.0. No implementation is implied.

### v7.4 — 2026-12-03
- Replaces AstroWind as the selected foundation for Home and the five concise discovery pages with an Astro project generated from the smallest starter option supported by the selected CLI release, plus reusable TGCV components.
- Retains Starlight for long-form content, integrated into the same Astro project and governed by the shared TGCV design system.
- Clarifies that AstroWind may be consulted selectively as an external component/pattern reference only; its full template, configuration and dependencies are not adopted.
- Updates the implementation-preparation sequence to verify the current Astro CLI starter options, Node.js requirements and Astro–Starlight compatibility before project creation or installation.
- Synchronises Home Experience v3.28, Content Blueprint v8.5 and Web Master Brief v4.4. No implementation is implied.

### v7.5 — 2026-12-03
- Selects the documented official Astro `minimal` starter using pinned `create-astro@5.3.3`.
- Records `astro@7.4.14`, `@astrojs/starlight@0.43.2`, Starlight's peer ranges and local Node.js compatibility.
- Requires reviewed no-install/no-git scaffolding inside the existing worktree, then a separate install/build integration test.
- Synchronises Home Experience v3.29, Content Blueprint v8.6 and Web Master Brief v4.5. No creation or implementation is implied.

### 29.4 Implementation status — Astro scaffold and Starlight declaration (2026-12-03)

The Astro implementation foundation has now been scaffolded in the existing repository worktree at `web/` using the official `create-astro@5.3.3` CLI and its `minimal` starter. The command used `--no-install --no-git`; no dependencies were installed and no nested Git repository was created.

The local package manifest declares exact versions `astro@7.4.14`, `@astrojs/starlight@0.43.2` and `@astrojs/markdown-remark@7.3.0`. The Astro configuration imports Starlight and declares the integration with the site title `TGCV`.

This is a verified scaffold and configuration-file state, not a verified working integration. Dependency installation, Starlight's content collection configuration, a development/build run and any resulting corrections remain pending. The approved information architecture remains unchanged: one Astro project, one TGCV design system, concise discovery pages and Starlight long-form pages.

### v7.6 — 2026-12-03
- Records successful minimal Astro scaffolding in `web/` and the exact local dependency declarations plus Starlight integration declaration.
- Separates scaffold/configuration completion from dependency installation, content collection setup and integration/build verification.
- Synchronises Web Master Brief v4.6, Home Experience v3.30 and Content Blueprint v8.7; no visitor-facing information architecture or publication readiness is implied.

### 29.5 Implementation status — integrated Astro/Starlight build (2026-12-03)

The approved one-project architecture has a verified technical foundation in `web/`: Astro `7.4.14`, Starlight `0.43.2` and `@astrojs/markdown-remark` `7.3.0` have been installed from the pinned manifest and lockfile. The Starlight `docs` collection is configured at `src/content.config.ts`. A production `npm run build` completed successfully, including static route generation and the Pagefind search index. This verifies the Astro–Starlight integration at build time.

The build currently contains only the Astro starter Home route and 404 route; no approved discovery-page routes or substantive Starlight pages exist yet. The `src/content/docs/library/` directory establishes the planned `/library/` content prefix but is empty. Non-fatal build warnings remain for the empty docs collection, the not-yet-configured optional `i18n` collection and the sitemap's missing `site` URL. These do not alter the approved information architecture or constitute publication readiness. Bilingual route implementation, content creation, shared design-system components and visitor-facing page implementation remain pending.


### v7.7 — 2026-12-03
- Records the installed, pinned Astro/Starlight dependency set and committed lockfile.
- Records the Starlight content collection configuration and successful production build with Pagefind index generation.
- Distinguishes build-time integration verification from implementation of the approved routes, content, design system or publication experience.
- Records the empty docs collection, optional `i18n` setup and sitemap `site` configuration as pending, non-fatal warnings.
- Synchronises Web Master Brief v4.7, Home Experience v3.31 and Content Blueprint v8.8; no visitor-facing information architecture changes.


### 29.6 Dirección estética compartida y sistema visual inicial (2026-12-03)

La arquitectura de páginas y las dos familias de presentación comparten una dirección **editorial técnico-contemporánea**: clara, sobria, abierta y estructurada, con una retícula coherente, alineaciones precisas, espacios en blanco generosos y jerarquía tipográfica legible. La identidad debe reflejar investigación aplicada, pensamiento sistémico e ingeniería de sistemas, transmitiendo rigor, exploración y construcción.

La misma identidad visual debe conectar las páginas breves Astro y las páginas extensas Starlight. La adaptación de componentes a cada formato no debe producir dos lenguajes visuales ni dos identidades distintas. Los diagramas y esquemas se emplean cuando aporten explicación y deben ser accesibles y fieles a la evidencia disponible.

**Paleta cromática inicial**
- TG / azul petróleo: `#176B78`.
- CV / terracota: `#9C542F`.
- Fondo principal: `#F7F7F4`.
- Texto principal / grafito: `#242B31`.
- Superficie secundaria: `#E9ECE9`.
- Texto secundario: `#667078`.

**Tipografía inicial:** IBM Plex Sans como familia común para titulares, cuerpo, navegación e interfaz. La escala, los pesos y las posibles excepciones quedan pendientes de prueba.

**Límites visuales:** evitar el aspecto genérico de IA/startup, gradientes neón, estética de consultoría o academia tradicional, exceso de tarjetas, paneles, iconos decorativos, sombras y bordes, y recursos abstractos que puedan sugerir resultados científicos no demostrados. No depender solo del color para comunicar estados o categorías.

La paleta y la tipografía quedan adoptadas como base inicial, no como sistema visual cerrado. Antes de implementación deben comprobarse contraste, legibilidad, estados interactivos, responsividad y consistencia entre Astro y Starlight. Esta decisión no modifica la arquitectura de navegación ni implica implementación o publicación.

### v7.8 — 2026-12-03
- Incorpora la dirección editorial técnico-contemporánea como lenguaje visual común a las dos familias de presentación.
- Registra la paleta inicial y IBM Plex Sans, con validación de contraste, legibilidad y responsividad pendiente.
- Explicita los recursos visuales que deben evitarse; no modifica rutas, navegación ni roles de página.
- Sincroniza Web Master Brief v4.8, Home Experience v3.32 y Content Blueprint v8.9.


### 29.7 Recursos visuales y experiencia responsive compartidos (2026-12-03)

Las páginas breves Astro y las páginas extensas Starlight compartirán cuatro criterios de presentación:

1. **Ilustraciones conceptuales:** recursos gráficos con función explicativa para hacer visibles sistemas, relaciones, capacidades, restricciones o transformaciones. Deben ser fieles al concepto descrito y distinguirse claramente de datos y resultados.
2. **Iconografía selectiva:** iconos lineales y discretos, usados solo cuando mejoren orientación o comprensión. No se utilizarán como decoración ni como sustitutos de texto.
3. **Composición editorial:** alternancia deliberada de texto, diagramas, ilustraciones, datos y espacio en blanco. La lectura y la jerarquía informativa prevalecen; no se convertirán sistemáticamente los contenidos en tarjetas.
4. **Adaptación real a móvil:** composición responsive diseñada y revisada en pantallas pequeñas, con reordenación, apilado y simplificación funcional de los elementos. No basta con reducir proporcionalmente el diseño de escritorio.

**Construcción dentro de la arquitectura aprobada**
- Astro implementará componentes TGCV reutilizables para las páginas de descubrimiento y sus recursos gráficos.
- Starlight mantendrá los contenidos extensos en el mismo proyecto y compartirá los fundamentos visuales y componentes compatibles, sin crear una identidad paralela.
- Diagramas e ilustraciones deberán disponer de alternativas textuales cuando aporten información, conservar etiquetas y relaciones en móvil y no depender solo del color.
- La validación cubrirá escritorio y móvil, contraste, legibilidad, navegación por teclado, estados interactivos y rendimiento.

**Límites:** estos criterios no cambian la arquitectura de información, las rutas, los destinos ni el contenido aprobado. El boceto de Home es una referencia de dirección, no una maqueta vinculante. No se incorporarán imágenes genéricas, iconos ornamentales ni recursos que sugieran evidencia inexistente. No se sacrificará accesibilidad o comprensión para reproducir literalmente una composición estática. Esta decisión no implica implementación.

### v7.9 — 2026-12-03
- Añade los cuatro criterios visuales comunes y su aplicación a las dos familias de presentación.
- Describe la construcción mediante componentes Astro reutilizables y coherencia visual con Starlight.
- Fija límites de accesibilidad, evidencia, contenido y adaptación móvil sin modificar rutas ni navegación.
- Sincroniza Web Master Brief v4.9, Home Experience v3.33 y Content Blueprint v9.0.


### 29.8 CTA del Hero: dos botones con excepción acotada (2026-12-03)

El Hero de Home dispone de dos acciones complementarias presentadas como botones:

- **Explorar el programa** / **Explore the programme** — acción principal, enlazada con Explora / Explore.
- **Ver el demostrador** / **View the demo** — acción secundaria, enlazada con el demostrador sintético de TGCV.

Los dos botones deben aparecer como una pareja coherente, con jerarquía visual inequívoca entre acción principal y secundaria. En móvil pueden apilarse o reorganizarse según el ancho disponible, manteniendo orden, legibilidad y facilidad de interacción.

Esta es una excepción limitada a los dos CTA del Hero. Todos los demás CTA de Home permanecen como enlaces de texto. No cambia el número ni el nombre de los destinos principales, las rutas aprobadas ni la arquitectura Astro + Starlight. Las rutas finales de destino se asignarán al implementar las páginas correspondientes; esta decisión no crea rutas nuevas.

### v8.0 — 2026-12-03
- Define los dos CTA del Hero como botones, con etiquetas bilingües y jerarquía principal/secundaria.
- Mantiene los restantes CTA de Home como enlaces de texto y no modifica navegación ni rutas.
- Sincroniza Web Master Brief v5.0, Home Experience v3.34 y Content Blueprint v9.1.


### 29.9 Separadores editoriales específicos de Home (2026-12-03)

Home podrá utilizar dos separadores gráficos breves y funcionales aprobados en el boceto:

- una línea horizontal corta y fina bajo la pregunta «¿Qué nuevas opciones aparecen cuando un sistema puede hacer algo que antes no estaba a su alcance?»;
- líneas verticales cortas y finas entre los cuatro conceptos cuando se presenten en paralelo.

Son recursos locales de jerarquía y lectura, no componentes decorativos reutilizables por defecto. La segunda regla constituye una excepción expresa a la ausencia previa de líneas internas entre los cuatro conceptos. Si el diseño móvil apila los conceptos, no se mantendrán líneas verticales; se resolverá la separación con espaciado y jerarquía. No cambia la arquitectura, los destinos, el contenido ni las reglas científicas, y no implica implementación.

### v8.1 — 2026-12-03
- Añade dos separadores editoriales discretos y acotados a Home: subrayado bajo la segunda pregunta y líneas verticales entre conceptos en disposición paralela.
- Resuelve la excepción a la regla anterior de no usar separadores internos entre conceptos y define su adaptación móvil.
- Sincroniza Web Master Brief v5.1, Home Experience v3.35 y Content Blueprint v9.2; no modifica rutas ni navegación.

### 29.12 Cabecera de navegación general (2026-12-03)

Cabecera global compartida por páginas de descubrimiento y contenidos Astro/Starlight. En escritorio, identidad compacta con wordmark continuo TGCV bicolor IBM Plex Sans, separador vertical fino y nombre completo en dos líneas; navegación Explora / Investiga / Aprende / Experimenta / Conecta y selector ES / EN. Aprende conserva su destino principal y un control desplegable independiente, accesible mediante teclado y pulsación (no solo hover), con Fundamentos, Cursos y guías y Lecturas. En móvil se prioriza visualmente el wordmark, manteniendo el nombre completo accesible, selector de idioma y control de menú accesible. Cabecera inicialmente no fija, ligera, sin sombras, CTA promocionales ni decoración. Mantener la identidad completa del Hero hasta revisar la posible redundancia en la composición integral. Los destinos y el cambio efectivo de idioma quedan pendientes de implementación; no simular su funcionamiento ni inventar rutas. Validar adaptación responsive, foco, teclado y legibilidad antes de publicación. Para las llamadas a la acción se conserva el infinitivo y para los nombres de navegación e invitaciones editoriales el imperativo. No modifica copy, arquitectura de destinos ni requisitos de publicación.

Sincronización: Web Master Brief v5.5, Information Architecture v8.2 y Home Experience v3.39.

### v8.2 — 2026-12-03
- Aprueba composición, comportamiento responsive y accesibilidad de la cabecera global; conserva identidad del Hero hasta revisión integral.

### 29.13 Identidad única en cabecera y corrección responsive (2026-12-03)

Decisión aprobada tras revisar la implementación inicial en escritorio y móvil. Sustituye las instrucciones anteriores de mantener la identidad completa en el Hero y priorizar únicamente el wordmark visible en la cabecera móvil. La cabecera global presenta en ambos formatos el wordmark continuo TGCV bicolor, separador vertical fino y nombre completo en dos líneas (ES/EN según idioma). En móvil se adapta la composición y, si el ancho lo requiere, se redistribuyen los controles de idioma y menú sin sacrificar la legibilidad del nombre. El Hero elimina íntegramente su bloque de identidad en ambos formatos y comienza directamente con la pregunta aprobada; conserva titular, descripción, CTA y alineaciones. El footer mantiene su composición. En móvil, el desplegable de Aprende muestra sus tres opciones debajo de la entrada principal, con sangría discreta, no lateralmente; se mantiene el comportamiento de escritorio y la accesibilidad. Los ajustes generales de espaciado se revisarán después de estas correcciones. No modifica rutas, copy ni requisitos de publicación.

Sincronización: Web Master Brief v5.6, Information Architecture v8.3 y Home Experience v3.40.

### v8.3 — 2026-12-03
- Elimina la duplicación de identidad del Hero, completa la cabecera móvil y corrige la disposición del submenú móvil.


### Scientific evidence reconciliation — 2026-12-04

The bilingual [evidence brief](archive/2026-12-04/TGCV_WEB_EVIDENCE_ACCESSIBILITY_VALUE_v0.1.md) and evidence portfolio v0.3 record the bounded synthetic causal contribution to a specific value indicator, conditional on explicit identification assumptions. Empirical identification, predictive evaluation and generalisation remain open. Historical design decisions and their original chronology are preserved; the completed scientific experiment does not itself approve a visitor-facing demonstrator, implementation change or publication. This reconciliation supersedes earlier statements of wholly open causal status only, not approved design or copy.

## Development sequencing — 2026-12-06

DEC-SP1-BILINGUAL-001: complete shared bilingual infrastructure, English Home and integrated ES/EN acceptance (PT1.1.1–PT1.1.3) before PT1.2 Explore. Accept each subsequent page in both languages before starting the next. Preserve approved routes, navigation, identity and Hero CTA; do not invent unavailable destinations. Learning and evidence use Starlight within the single Astro project. Experiment presents the integrated Full Chain/VALUE demonstrator, not two independent applications; detailed functional design remains pending. Local acceptance does not authorize publication.

### v8.5 — 2026-12-06
- Records approved development decisions without rewriting historical sections or authorizing implementation.

### CD1.5 — Current reference reconciliation (2026-12-06)

Historical references at CD1.5: Master Brief v5.25, Information Architecture v8.6, Content Blueprint v9.5, Home Experience v3.60 and Home Copy v2.17. Earlier version references in historical decisions retain their original meaning; this metadata reconciliation changes no visitor-facing copy, design decision or implementation. The branch in the header identifies the intended integration branch; this revision is prepared in `web/f0-documentation-consolidation` pending authorized CD1.6 integration.


## DEC-WEB-HERO-001 · 2026-12-13 — Imágenes representativas de Hero
Dirección aprueba una imagen representativa de la idea central en cada Hero de las seis páginas principales (Home, Explora, Investiga, Aprende, Experimenta, Conecta), como familia visual coherente, evocadora y sobria. Una imagen principal por Hero; diagramas interiores solo cuando aporten comprensión, iconografía limitada y funcional, espacio en blanco y jerarquía tipográfica. No usar decoración redundante ni imágenes como evidencia científica. Composición responsive, recursos optimizados, procedencia/licencia verificadas, texto alternativo según función, contraste y legibilidad; no incrustar copy en la imagen. Las metáforas de las restantes páginas son orientativas, no activos aprobados. Explora conserva paisaje montañoso con camino y prolongación gráfica de la trayectoria; Home incorpora imagen sin alterar copy, CTA, identidad ni secuencia editorial. Selección y producción de activos pendientes; no implica integración, despliegue, reapertura de PT1.1 ni nuevo WP.

Referencias vigentes para esta decisión: Master Brief v5.27, IA v8.7, Content Blueprint v9.6, Home Experience v3.62, Home Copy sin cambios y Explore Experience/Copy v2.0. Las referencias históricas conservan su sentido.

## DEC-WEB-DESIGN-002 · 2026-12-14 — Estándar visual transversal aprobado

Dirección adopta Home v3 (`TGCV-Home-boceto-v3.html`) como referencia visual definitiva y Home y Explora conjuntamente como estándar de look & feel de TGCV Web, aplicable a todas sus páginas con adaptación a su función, incluidas las familias de navegación y contenidos. No es una plantilla rígida. Complementa DEC-WEB-HERO-001 y DEC-WEB-ID-002; prevalece sobre orientaciones visuales anteriores incompatibles, sin alterar la autoridad editorial o científica.

- Hero con una imagen representativa aprobada, integrada mediante transición gradual hacia el texto, composición responsive y legibilidad; preservar activos originales y sus condiciones de uso.
- IBM Plex Sans, titulares contundentes, jerarquía clara, mismo peso y tamaño en las dos frases del Hero de Home, diferenciadas por color corporativo.
- Composición compacta, aprovechamiento horizontal, espaciado proporcionado, transiciones naturales y fondos suaves selectivos; evitar repetición monótona, decoración redundante y tarjetas innecesarias.
- Iconografía SVG compartida; los cuatro conceptos de Home reutilizan exactamente layers, gear, brain y target de Explora (tres primeros TG, último CV).
- CTA editoriales con flecha a la derecha y subrayado en hover/foco; botones reservados para acciones principales. No activar destinos pendientes.
- Footer legible, identidad y descripción con mayor anchura (aproximadamente 40 % en escritorio), adaptación responsive. El Footer compartido reutiliza el componente Brand de la cabecera con L1 y el descriptor de la página en dos líneas (DEC-WEB-IDENTITY-003). Solo se adaptan escala y espaciado.
- Accesibilidad, contraste, teclado, foco, equivalencia ES/EN y recursos optimizados; diagramas funcionales, no evidencia científica por sí mismos.

Home: Hero #F7F7F4; El potencial de los sistemas #EEF4F3; Cuatro conceptos #FFFFFF; De las posibilidades al valor #FBF5EE (arena suave); De la exploración a la práctica #FFFFFF; Descubre TGCV #EEF4F3; Footer #E9ECE9. Esta distribución es específica de Home; las demás páginas adaptan el lenguaje visual a su contenido.

**Invariancia editorial y funcional:** conservar literalmente textos, títulos, traducciones, imágenes aprobadas, orden de secciones, CTA y destinos, funcionalidades y arquitectura. Mantener texto y espacio previsto para Playground, sin anticipar integración experimental. El HTML es referencia visual, no sustituto de Astro ni de los recursos corporativos originales.

**Estado:** decisión estratégica aprobada y vigente desde 2026-12-14. Referencia de Explora: candidato `deacad3f44da93c361fee6663e0d7db1f929940e`. Custodia íntegra del HTML en TGCV-Evidence, manifiesto SHA-256, recuperación remota, implementación integrada Home ES/EN, capturas, pruebas proporcionadas e invariancia y seguimiento corresponden al mandato Codex ya autorizado. No se declaran realizados por este registro. Sin nuevo WP, reapertura PT1.1, integración protegida, publicación, despliegue ni inicio PT1.3. Aplicar GOV-003 y preservar reservas QA vigentes.

## DEC-WEB-NAV-002 · Unificación de la navegación principal · 2026-12-15

**Estado: aprobada por Dirección.** Esta decisión prevalece sobre las disposiciones anteriores incompatibles relativas al menú desplegable de Aprende/Learn.

- Navegación principal plana, cinco destinos equivalentes: Explora / Investiga / Aprende / Experimenta / Conecta; EN: Explore / Investigate / Learn / Experiment / Connect.
- Aprende/Learn es una única página de entrada Astro, sin submenú ni desplegable en Header, escritorio o móvil, ES/EN. Mantiene Fundamentos, Cursos y guías y Lecturas como secciones de contenido, no como opciones del menú principal.
- Los contenidos de detalle se organizan en Starlight integrado en el mismo proyecto Astro: cuatro fundamentos, libro y futuras guías, artículos y publicaciones. Conservar navegación contextual, jerarquía, equivalencia bilingüe y URLs estables; activar únicamente destinos reales autorizados.
- Conservar identidad, Footer, accesibilidad, selector de idioma y comportamiento responsive. Revisar enlaces de Home y demás páginas afectados; no eliminar destinos de detalle por retirar el desplegable.
- Implementación del Header común y página Aprende durante PT1.4, conforme a EXEC-003 y DEC-WEB-GOV-003. Validar navegación ES/EN, escritorio/móvil, teclado, foco, estado activo y ausencia de regresiones. No implica autorización de publicación ni altera el contrato de publicación íntegra bilingüe del libro; Parte I en candidata privada.
- Learn Experience deberá incorporar esta decisión. La propuesta de Copy, composición e imagen Hero permanece pendiente de aprobación específica.


## DEC-WEB-PT2.1-DESIGN-001 · Starlight Experience (2026-12-15)

Dirección acepta el boceto v0.1 como referencia visual de PT2.1. La especificación canónica es [Starlight Experience](TGCV_WEB_STARLIGHT_EXPERIENCE_v0.1.md). Una plataforma Astro, identidad y navegación global compartidas, árbol documental, lectura central e índice contextual accesible en todos los tamaños; búsqueda real del corpus, equivalencia ES/EN y rutas autorizadas. Validación de tres tipos de documento en cinco viewports y dos idiomas (30 combinaciones), build, accesibilidad y no regresión. El boceto no acredita implementación ni publicación. Incorporar fundamentos e investigación antes del libro conforme a EXEC-003 y SP2-IE. Sin cierre ni autorización de despliegue.


## DEC-WEB-PT2.1-NAV-001 · Arquitectura documental y contrato de rutas (2026-12-15)

Aprobado por Dirección. Starlight mantiene una biblioteca integrada en Astro, con seis corpus y segmentos técnicos comunes ES/EN. Prefijos ES: `/library/foundations/`, `/library/research/`, `/library/book/`, `/library/readings/`, `/library/guides/`, `/library/legal/`. EN añade `/en` al prefijo ES. Identificadores estables por documento, correspondencia bilingüe explícita, referencias cruzadas del mismo idioma y activación solo de destinos reales autorizados. No confundir rutas provisionales /library/preview/ con rutas definitivas.

- Fundamentos: pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional, construcción de valor.
- Investigación: visión y posicionamiento, concepto y Core, evidencias y preguntas abiertas, impacto y transferencia, mapa de oportunidades, guía de investigación. Las fichas de evidencia pertenecen a este corpus, sin duplicación científica.
- Libro Valor Transformacional / Transformational Value: Parte I (capítulos 1–6, síntesis y reflexión), Partes II y III, anexos, glosario y referencias según fuente editorial aprobada. Integración privada progresiva, publicación pública íntegra bilingüe únicamente.
- Lecturas: artículos y publicaciones autorizados.
- Guías: contribución y demostrador, según sus paquetes.
- Información legal: condiciones, privacidad y licencias autorizadas.

Conexiones: Explora → Fundamentos; Investiga → Investigación y evidencias; Aprende → Fundamentos, Libro y Lecturas; Experimenta → Guías de experiencias; Conecta → Guía de contribución; Footer → Legal y licencias. Una fuente editorial por documento, menú ampliable, búsqueda del corpus autorizado. Validar correspondencia de rutas, enlaces, navegación, búsqueda y ausencia de destinos inexistentes en ambos idiomas. La aprobación no acredita implementación, QA, cierre PT2.1 ni publicación. Siguiente corpus PT2.2 conforme EXEC-003.


### DEC-WEB-SCI-001 (2026-12-16)

Dirección aprueba comunicación científica mediante contenidos de Investigación y fichas resumen F3 ES/EN, sin enlaces ni exposición de artefactos internos. Mantener referencias externas, fuentes originales de datos, trazabilidad interna y reservas científicas. No se exige acceso público a originales; STOP materiales y permisos siguen vigentes. Cierre administrativo PT3.4 sujeto a contraste de criterios restantes y TRACK; no equivale a verificación material integral.

## BE-11 · Recursos complementarios de Learning — aprobado 2026-12-17
Añadir familia interna /library/explorers/ y /en/library/explorers/ con segmentos counterfactual, possibilities-and-value, distribution-and-pareto. No altera los seis corpus editoriales ni menú global Aprende directo. Una aplicación Astro; páginas complementarias, no duplicación ni subdominio. Activación solo tras aceptación y disponibilidad. Contrato BE-11: ed7c86f4edc2a8d407c72dc3224a0678c96ca090.

## DEC-WEB-STARLIGHT-003 · 2026-12-17

Tres portadas definitivas ES /library/foundations/, /library/research/, /library/book/; EN añade /en. Portada/Overview como primer acceso de cada grupo documental. Home y Explora enlazan los cuatro conceptos a sus documentos; Investiga enlaza portada, concept-core y evidence; Aprende enlaza portada de Fundamentos, documentos individuales, Libro e Investigación. Lecturas, guías, legal y experiencias mantienen puertas de disponibilidad. No cambiar rutas existentes.

Decisión de Dirección: [DEC-WEB-STARLIGHT-003](DEC-WEB-STARLIGHT-003.md). Candidato técnico `web/pt2-4-f2-f3-integrated` SHA `1cd4f6991a4ffb4a08beac62b10b116ff4b9e592`. Enmienda limitada a estas materias; preservar el historial y demás requisitos. Implementación candidata, textos nuevos y composición sujetos a revisión; QA y aceptación pendientes. Sin autorización de publicación.


## DEC-WEB-STARLIGHT-003 · Revisión de Dirección 2026-12-17

Enmienda vigente que prevalece sobre instrucciones anteriores incompatibles, preservando su historial. Candidato acumulado `2d6bf4a6c277f9b55e26fdc24b5f3acc0029bb6c` (`web/starlight-003-visual-corrective`). Requisitos aprobados; QA visual y aceptación integrada pendientes. No autoriza publicación.

Home conserva su sección conceptual y orden. Títulos de los cuatro conceptos enlazan directamente a Starlight; tres TG y cuarto CV, peso 600 en candidato, sin subrayado en reposo y subrayado hover/foco. Aprende se diferencia por capacidades del lector; Starlight desarrolla el conocimiento. No duplicar la función editorial de Home en Aprende.
Introducción/Introduction sustituye Portada/Overview en los tres grupos Starlight. Fundamentos e Investigación comparten patrón splash del libro, adaptado a su función; Investigación utiliza seis iconos originales en Hero en lugar de V01. Iconos de Fundamentos sin fondo opaco en introducción y documentos, ambos temas. Suprimir CTA internos de salto Descubre los fundamentos/Explore the foundations y Descubre la investigación/Explore the research; conservar cuatro y seis accesos directos respectivamente. Fundamentos elimina también bloque Continúa explorando. Conservar CTA de entrada desde páginas principales. Retirar aviso editorial visible de los ocho documentos de Fundamentos, sin alterar reservas científicas ni estado administrativo. Compilación integrada debe generar staging del libro para el SHA técnico exacto, crear preview, build y comprobar Pagefind, rutas, temas, responsive y ausencia de CTA redundantes.
Aprende enlaza los cuatro títulos de capacidades a los documentos de Fundamentos y conserva el CTA general a Introducción. No cambiar rutas.

## Reconciliación normativa PT2.6-COPY-05 · 2026-12-19
Conservar cinco destinos principales y cuatro áreas footer. Legal: Aviso legal y condiciones de uso, Privacidad, Cookies y almacenamiento; Investigación abierta y software: enlaces a secciones de Licencias y reutilización. Un documento por idioma y familia, sin duplicados. Rutas concretas pendientes de contraste técnico. Conecta y guía con enlaces contextuales; no contacto separado.
Fuente: [PT2.6-DESIGN-001](development/work-packages/EXEC-002/PT2.6-DESIGN-001.md). Esta adenda prevalece sobre instrucciones incompatibles anteriores, sin alterar registros históricos ni autorizar publicación. DEC-WEB-PT2.6-PROD-F4.

## DEC-WEB-FOOTER-NAV-001 · Navegación secundaria (2026-12-19)

Dirección confirma que las cinco entradas de «Descubre TGCV» / «Discover TGCV» del footer global deben ser enlaces funcionales en ambos idiomas, al mismo destino que la cabecera; la activación exclusiva de Conecta era una regresión de implementación, no una restricción de arquitectura. Aplicable a Home, restantes páginas principales y Starlight mediante el componente compartido. Fuente única de rutas: `available` de `web/src/lib/site-navigation.ts`.

| Destino ES / EN | Ruta ES | Ruta EN |
|---|---|---|
| Explora / Explore | /explora/ | /en/explore/ |
| Investiga / Investigate | /investiga/ | /en/investigate/ |
| Aprende / Learn | /aprende/ | /en/learn/ |
| Experimenta / Experiment | /experimenta/ | /en/experiment/ |
| Conecta / Connect | /conecta/ | /en/connect/ |

Mantener las cuatro áreas y etiquetas aprobadas; no añadir Contacto/Contact independiente. La disponibilidad de las rutas principales es independiente del gate de Legal y licencias y de la activación del contacto. Candidato [897bb8db](https://github.com/jcarmonabastida-pixel/TGCV/commit/897bb8db81cfeef6b519501a90b525fb77009fa9) en `web/pt2-6-legal-001`; prueba focalizada pendiente. Sin autorización de publicación ni integración en main.

## Reconciliación transversal · DEMO R6 / GUÍA / LECTURAS · 2026-12-22

**Vigencia y alcance.** Dirección autoriza la reconciliación de los documentos maestros con todo el conjunto de cambios del demostrador, la guía y las lecturas. R6 y guía, incluidos CTA y ajuste tipográfico, están aceptados, cerrados e integrados en `web/integration-current-001` @ `cc7a619746626fa142627fc7774f57032315dd12`. Lecturas: candidato `web/pt2-readings-001` @ `34d86d81d5975785d823502b1581a3adee21785e`, [QA focalizada PASS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047), revisión editorial/visual y autorización de integración pendientes. No se convierte esta reconciliación en aceptación anticipada de Lecturas; no publicar ni modificar main. Esta adenda prevalece sobre previsiones incompatibles de los antecedentes, que se conservan como histórico.

| Objeto | ES | EN |
|---|---|---|
| Experimenta | /experimenta/ | /en/experiment/ |
| Guía del demostrador | /library/guides/demonstrator/ | /en/library/guides/demonstrator/ |
| Aprende | /aprende/ | /en/learn/ |
| Índice Lecturas (candidato) | /aprende/lecturas/ | /en/learn/readings/ |
| Más allá de optimizar (candidato) | /aprende/lecturas/mas-alla-de-optimizar/ | /en/learn/readings/beyond-optimisation/ |
| El espacio de lo posible (candidato) | /aprende/lecturas/el-espacio-de-lo-posible/ | /en/learn/readings/the-space-of-possibilities/ |
| Construir valor (candidato) | /aprende/lecturas/construir-valor-en-sistemas-cambiantes/ | /en/learn/readings/building-value-in-changing-systems/ |

- La navegación global no añade menú de Lecturas ni de instrumentos. Experimenta contiene la entrada única del demostrador y enlaza la guía en Starlight; la guía devuelve a Experimenta y enlaza Fundamentos y Explora. Artefactos, resultados y trazas pertenecen al workspace; no son nuevas rutas públicas.
- Aprende es página de entrada a Fundamentos, Cursos y guías y Lecturas; Fundamentos y Libro conservan Starlight. Lecturas se abre en una colección independiente de la biblioteca con artículos por slug localizado y selector de idioma equivalente. El índice de lectura y cada artículo conservan el header/footer globales. La previsión anterior de `/library/readings/` como corpus Starlight se sustituye, para este candidato, por las rutas indicadas; no introducir rutas simuladas, duplicadas ni redirecciones de rutas que nunca estuvieron operativas. No prometer indexación sin verificación.
- Las demás rutas principales y corpus vigentes no se cambian. Disponibilidad legal y contacto, infraestructura y publicación permanecen sujetas a sus gates propios.

Fuentes: [acta R6 y cierre de F4](development/work-packages/EXEC-003/PT4.8/R2-FID-008-ACTA-ACEPTACION-R6.md) · [acta guía PT4.11/PT2.7](development/work-packages/EXEC-003/PT4.11/PT4.11-PT2.7-GUIA-001.md) · [propuesta Lecturas PT2.8](development/work-packages/EXEC-003/PT2.8/PT2.8-LECTURAS-001.md).


## DEC-WEB-LECTURAS-CLOSE-001 · 2026-12-22

Dirección considera conformes las lecturas, el estilo, la navegación y los metadatos, y condiciona la conformidad definitiva de la página a que la introducción de la portada aproveche el ancho útil de página. Se ejecuta exclusivamente ese cambio en [38f31802](https://github.com/jcarmonabastida-pixel/TGCV/commit/38f3180258319b301594fc4e8bcec35776d30b35): se elimina `max-width: 48rem` de `.index-heading` sin cambiar el límite de ancho de los artículos, el texto, las rutas, tarjetas, metadatos ni el resto de la web. Cotejo de diff: un archivo, una línea eliminada y sustituida por una, 0 commits divergentes. Condición documental satisfecha; Dirección autoriza integración definitiva. PASS de las cuatro pruebas de Lecturas ES/EN escritorio/móvil [run 51074994193](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51074994193) corresponde al SHA 5901363ae43ab8fa5c08b7f8f540394496aa4126; no se atribuye ese PASS al ajuste CSS posterior ni se repiten pruebas automatizadas por el cambio tipográfico. Sin publicación ni main.

Las ocho rutas de Lecturas recogidas en la adenda de reconciliación (dos índices, seis artículos) quedan aceptadas como arquitectura definitiva. Se elimina el carácter provisional de la previsión de Lecturas independiente de Starlight, sin añadir rutas a su biblioteca ni navegación global.


## DEC-WEB-STARLIGHT-COR-001 · 2026-12-22

Dirección autoriza la segmentación contextual de experiencias documentales antes del cierre de PT2.8. Fundamentos e Investigación comparten Biblioteca; Valor Transformacional tiene navegación propia de Libro; Guías forman un contexto funcional; Legal es área institucional con navegación exclusiva y acceso por footer/contexto; Lecturas conserva su sección Astro independiente. Una aplicación Astro/Starlight y Pagefind compartido, conservación de rutas, idiomas, contenidos, fuente editorial y PREVIEW_ONLY. Sin levantar gate legal, habilitar contacto ni autorizar publicación. Paginación interna por contexto. En este corte se conserva el renderer Starlight para Legal sin migrar rutas/layout. Correctivo acotado pendiente de verificación y conformidad técnica. Diseño, diagrama y criterios: [PT2.8-STARLIGHT-COR-001](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT2.8/PT2.8-STARLIGHT-COR-001.md).


## DEC-WEB-STARLIGHT-COR-001-CLOSE · PT2.8-CLOSE-001 · 2026-12-22

Dirección confirma la navegación y el espacio legal en desarrollo y responde «Autorizado» a la aceptación del correctivo, integración definitiva, aceptación/cierre PT2.8 y F2 y sincronización TRACK. Candidata [862830e9](https://github.com/jcarmonabastida-pixel/TGCV/commit/862830e9b881dc13767c33edb1509bf907423f94) integrada en web/integration-current-001 por fast-forward verificado (1 commit, 5 archivos, 0 divergencias, 0/0 posterior). Seis contratos PASS, compilación local 108 páginas con Pagefind y MOI PASS; recepción humana favorable. Biblioteca, Libro, Guías y área Legal tienen navegación exclusiva según contexto (Fundamentos/Investigación juntos); Lecturas intacta. Se preservan rutas, búsqueda global, PREVIEW_ONLY y aislamiento legal. No se vuelve a ejecutar QA. F2/SP2 aceptado y cerrado con reservas; PT5.1 queda pendiente. Sin publicación ni main. [Acta de cierre](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT2.8/PT2.8-CLOSE-001.md).


## DEC-WEB-CTA-EXPLORA-PT5.1-001 · 2026-12-22

Dirección autoriza rectificar únicamente el destino del CTA bajo el diagrama A/B en Explora: «Experimenta cómo cambian las posibilidades de transformación →» / «Experiment with how transformation possibilities change →» apunta ahora a `/experimenta/#demonstrator` / `/en/experiment/#demonstrator`, directamente al Demostrador Integrado TGCV ya aceptado. Sustituye la decisión anterior que enlazaba al Playground de Home; este último permanece intacto y diferenciado como experiencia introductoria. No cambian copy, estilo, ubicación, CTA de cierre ni rutas. [Candidato a92c9a1c](https://github.com/jcarmonabastida-pixel/TGCV/commit/a92c9a1cfe1c5bc5157e4cf37059fb9529c19379) integrado por fast-forward verificado desde 862830e9, dos archivos (componente ES/EN compartido y prueba E2E actualizada), sin nueva ejecución de QA. Verificación focalizada en la compilación privada PT5.1, pendiente de recepción. No se toca main, publicación ni gates.


**PT5.1 · MOI-PT5.1-REF-001 (2026-12-23):** Dirección aprueba la revisión contextual de las 16 oportunidades y la matriz ámbito × necesidad. Nuevo catálogo v0.2.2 (88 correspondencias: 64 directas, 24 complementarias, 16 caracterizadas y 72 sin caracterizar), revisión editorial v1.1. Se conservan las 83 correspondencias anteriores y sus clases, se precisan 12 justificaciones ES/EN y se añaden cinco relaciones directas: OP-12/A1/N2, OP-12/A2/N2, OP-16/A4/N6, OP-14/A5/N6 y OP-05/A5/N5. OP-14/A4/N6 permanece complementaria: la capacidad tecnológica habilita posibilidades, no garantiza valor. En Home y Starlight, cuando ambos filtros están completos, la tarjeta muestra la justificación del contexto exacto y tipo de relación; la contribución general se conserva en detalle, sin duplicar la justificación. No se modifican filtros, constelación, rutas, activos, caracterizaciones, reglas de no herencia, ni se presuponen resultados o aplicaciones acreditadas. Fuente canónica `06_WEB/MOI/MOI-CATALOG-DATA-v0.2.2.json`, aprobación `06_WEB/MOI/MOI-EDITORIAL-APPROVED-v1.1.json` y acta `06_WEB/MOI/MOI-PT5.1-REF-001.md` prevalecen para este corte sin reescribir hitos históricos. Candidato a20bfa289cfd72f15a2a99340a3aecbd71f4cb5b; proyección determinista PASS, contratos MOI 123/123 PASS y 120 renderizados aislados (30 combinaciones × ES/EN × compacto/completo) PASS. E2E focalizado preparado, no ejecutado; compilación privada y recepción humana pendientes. No se reabre el cierre anterior ni se modifica TRACK, integración, main o producción.
