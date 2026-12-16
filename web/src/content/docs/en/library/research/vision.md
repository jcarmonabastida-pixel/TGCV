---
title: "Vision and positioning"
---

## Beyond what a system does

Imagine two organizations delivering the same service today. One can adapt it to new needs, combine resources and access alternative technologies; the other depends on a rigid configuration. Their present outcomes may be similar, but their possibilities for evolution differ. Understanding that difference requires looking beyond what a system is or does to what it can become capable of doing and how those possibilities change.

This is the question organizing TGCV: how do a system's possibilities for transformation themselves change, and what consequences does that dynamic have for its evolution and value construction?

## From possibilities to transformation

A possibility is not yet a realized action. An AI agent may have a tool whose use is not authorized; infrastructure may be repaired before the external conditions for using it are restored. Studying these situations requires distinguishing candidate transformations from those accessible under current conditions.

The interest lies not only in identifying alternatives but in understanding how they emerge, disappear or are reconfigured and how this changes future trajectories. This perspective connects systems thinking, which situates possibilities in context, with systems engineering, which provides ways to represent and study their changes. It also introduces two complementary questions: how to recognize and navigate those possibilities (transformational intelligence), and how to evaluate their consequences (value construction).

## Dialogue with the scientific literature

How far does this way of looking at systems contribute something we do not already know? To answer, we conducted a systematic literature review comparing analytical architectures and deliberately seeking prior work capable of challenging our proposal. Similar words were not enough: we needed to compare what each approach represents, how it explains change and which consequences it enables us to study.

### Possibilities themselves evolve

![Dialogue with scientific literature](/images/research/V02-en.svg)

Research on self-adaptive systems provides a particularly close starting point. [Gheibi and Weyns (2024)](https://doi.org/10.1145/3636428) study adaptation spaces whose options can disappear or emerge over time. This contribution requires acknowledging that changing accessible options are not novel in themselves. Reconfigurable transition systems and reactive graphs ([Cunha et al., 2026](https://doi.org/10.1007/978-3-031-94748-3_9)) offer another perspective: transition structures themselves can change during execution.

The same concern appears in a very different context. [Dagnino and Mariani (2007)](https://doi.org/10.1007/978-3-540-49465-2_17) study the coevolution of organizational capabilities and opportunities, distinguishing potential and realized possibilities. Dynamic capabilities literature ([Teece et al., 1997](https://doi.org/10.1002/%28SICI%291097-0266%28199708%2918%3A7%3C509%3A%3AAID-SMJ882%3E3.0.CO%3B2-Z)) places capability transformation within strategic adaptation. Dialogue between these disciplines raises the question of shared analytical distinctions without equating a business capability with a software transition.

### Possibilities are not all of the same kind

Reachability and viability research studies which states can be reached under given constraints ([Maidens et al., 2013](https://doi.org/10.1016/j.automatica.2013.03.020)). Work on possibility spaces by [Ross et al. (2025)](https://doi.org/10.1111/ejn.70038) focuses on available outcomes. The adjacent possible ([Devereaux et al., 2024](https://doi.org/10.1007/s00191-024-00855-9)), generativity and expressive ranges ([Smith and Whitehead, 2010](https://doi.org/10.1145/1814256.1814260)) examine how new configurations and outcomes emerge. Model-driven engineering studies transformations and design spaces.

These perspectives are complementary but not necessarily equivalent: an accessible operation, a reachable state and a possible outcome are distinct objects. This distinction directed the comparison towards transformation identity and conditions enabling execution, rather than merely counting options.

### From prior work to a testable contribution

The review compared terminological similarity, construct equivalence, structural equivalence and absorption of the complete architecture. It examined whether prior work explicitly represented the system, accessible transformations, admissibility conditions, temporal change, relationships with reach and trajectory, and explanatory mechanisms.

Within documented coverage, the review did not identify complete architectural absorption. Subsequent comparisons nevertheless recognized substantial local redundancy, particularly in adaptation spaces. The candidate contribution was thus refined: a minimal transversal translation architecture preserving domain semantics and distinguishing accessibility, execution, reachability, trajectory, outcome and value.

The scientific question is not whether we can rename known concepts, but whether translation identifies relevant distinctions that other representations do not make explicit. That question is open to testing and falsification.

## From scientific proposal to testing
The formulation becomes scientifically interesting when it supports testable questions. Do accessible spaces actually change? Is that change distinct from reachability? Can it causally influence trajectories and value? The programme has addressed these questions through complementary designs.

Research on software package versions has shown that accessible possibilities frequently change and that their change is distinct from potential reachability change. Rural banking research has identified a bounded empirical causal contribution to subsequent trajectories. A synthetic experiment on continuity of admission has established a bounded causal contribution to a value endpoint. These findings are not interchangeable: they address different questions through different designs.

The scientific horizon is to establish when the representation adds information, when relationships are identifiable and when translation preserves meaning. Negative findings and identification boundaries are part of that horizon.

The next step is to build the language for studying these questions: Concept and Core.

## Scientific references

- Gheibi, O. & Weyns, D. (2024). Dealing with Drift of Adaptation Spaces in Learning-based Self-Adaptive Systems Using Lifelong Self-Adaptation. ACM Transactions on Autonomous and Adaptive Systems, 19(1), article 5, 57 pp. [DOI](https://doi.org/10.1145/3636428).
- Cunha, J., Madeira, A. & Barbosa, L. S. (2026). Paraconsistent Reactive Graphs. SEFM 2024 Collocated Workshops, LNCS 15551, 105–111. [DOI](https://doi.org/10.1007/978-3-031-94748-3_9).
- Dagnino, G. B. & Mariani, M. M. (2007). Dynamic gap bridging and realized gap set development: The strategic role of the firm in the coevolution of capability space and opportunity space. Innovation, Industrial Dynamics and Structural Transformation, 321–341. [DOI](https://doi.org/10.1007/978-3-540-49465-2_17).
- Teece, D. J., Pisano, G. & Shuen, A. (1997). Dynamic Capabilities and Strategic Management. Strategic Management Journal, 18(7), 509–533. [DOI](https://doi.org/10.1002/%28SICI%291097-0266%28199708%2918%3A7%3C509%3A%3AAID-SMJ882%3E3.0.CO%3B2-Z).
- Maidens, J. N., Kaynama, S., Mitchell, I. M., Oishi, M. M. K. & Dumont, G. A. (2013). Lagrangian methods for approximating the viability kernel in high-dimensional systems. Automatica, 49(7), 2017–2029. [DOI](https://doi.org/10.1016/j.automatica.2013.03.020).
- Ross, L. N., Jirsa, V. & McIntosh, A. R. (2025). The Possibility Space Concept in Neuroscience: Possibilities, Constraints, and Explanations. European Journal of Neuroscience, 61(5), e70038. [DOI](https://doi.org/10.1111/ejn.70038).
- Devereaux, A., Koppl, R. & Kauffman, S. (2024). Creative evolution in economics. Journal of Evolutionary Economics, 34, 489–514. [DOI](https://doi.org/10.1007/s00191-024-00855-9).
- Smith, G. & Whitehead, J. (2010). Analyzing the Expressive Range of a Level Generator. Proceedings of the 2010 Workshop on Procedural Content Generation in Games, article 4, 1–7. [DOI](https://doi.org/10.1145/1814256.1814260).
