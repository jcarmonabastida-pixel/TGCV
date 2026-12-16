---
title: "Concept and Core"
---

The question introduced in Vision and positioning requires a representation distinguishing the system, its transformation possibilities and the consequences of their changes. We build that representation step by step, from system to value.

## System and representation

### What do we need to represent?

![Research conceptual illustration](/images/research/V03-en.svg)

Return to the AI agent example. The agent, its tools and configuration form part of the system under study. External authorization conditions may change without any task being executed. Explaining which operations become available requires distinguishing the system from the representation of its possibilities.

This distinction follows from a review of the scientific architecture: accessible space depends on the system and its conditions, but making it explicit is indispensable when studying how it changes. No additional ontological entity needs to be postulated.

The current ontological core is the system S. Accessible space is not a second independent ontological object: it is an analytical representation of the system under relevant conditions. Interaction may explain changes in system and context without constituting an additional primitive.

$$\mathrm{Core}_{ontological}=S$$
$$T_{\mathrm{acc},t}=F(S_t,C_t,L)$$

Let $U_\tau$ be the declared candidate universe and $P_\tau$ a pre-execution accessibility rule:

$$T_{\mathrm{acc},t}=\{\tau\in U_\tau\mid P_\tau(S_t,C_t,L)=1\}$$

Here $C_t$ represents context and $L$ constraints, resources and admissibility conditions. A candidate transformation is not a state, nor does its execution alone establish that it was accessible under the original decision conditions. The rule cannot use future information or the outcome it is intended to explain.

## Dynamics

### When a transformation changes other possibilities

![Research conceptual illustration](/images/research/V04-en.svg)

Executing an operation may modify system state; external conditions may also change without the system executing any operation. In both cases we compare accessible structure before and after. Granting modification permission to an agent may open one alternative while simultaneously revoking query permission closes another. The number of alternatives could remain unchanged while their composition changes.

The current scientific formulation expresses structural change, not scalar subtraction:

$$\Delta T_{\mathrm{acc}}(t,t+1)=T_{\mathrm{acc},t+1}\not\simeq T_{\mathrm{acc},t}$$

The notation represents structural difference under declared semantics; it does not itself assign a magnitude or evaluative sign.

The central phenomenon is change in accessible structure. For comparable sets A and B at consecutive times, the following decomposition is a didactic set-theoretic derivation, not an additional axiom:

$$A=T_{\mathrm{acc},t},\quad B=T_{\mathrm{acc},t+1}$$
$$G=B\setminus A,\quad D=A\setminus B,\quad K=A\cap B$$

For finite sets, $|B|-|A|=|G|-|D|$. Strict expansion retains previous alternatives and adds others; strict contraction loses alternatives without adding others; persistence retains the set; reconfiguration combines gains and losses. Reconfiguration may preserve or change cardinality.

Didactic example: A contains a,b,c and B contains a,b,d. Both have three elements, but c ceases to be accessible and d becomes accessible. Counting alternatives does not detect this change.

## From accessibility to reachability: a formal example

![Research conceptual illustration](/images/research/V05-en.svg)

Accessibility asks which transformations are admissible now. Reachability asks which configurations those operations can attain. To illustrate the distinction, consider a deterministic one-step model with transition function $f(s,\tau)$. This is a didactic instantiation, not a universal definition of Reach.

$$R_1(s)=\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}$$

Suppose distinct operations a and b lead to configuration x, while c leads to y. If a and c are initially accessible and b and c subsequently become accessible, transformation space changes but the destination set remains {x,y}. Removing c reduces reach to {x}. Adding an operation leading to z introduces a new destination. Comparison requires explicit conditions and transition semantics.

For a didactic finite-horizon extension, define $R_0=\{s_0\}$ and:

$$R_{h+1}=\bigcup_{s\in R_h}\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}$$

This recurrence assumes the state contains the conditions required to evaluate each transition; changing context, constraints or time must be represented explicitly. It does not assume real systems are deterministic or imply that empirical one-step potential reachability research has validated longer horizons.

An admissible trajectory of length n can be represented as:

$$\omega=(s_0,\tau_0,s_1,\ldots,\tau_{n-1},s_n),\qquad \tau_i\in T_{\mathrm{acc}}(s_i),\quad s_{i+1}=f(s_i,\tau_i)$$

Two trajectories may reach the same destination with different operations, costs or durations. Destination sets need not retain this information. A possible trajectory is not a realized trajectory.

## From outcome to evaluation

![Research conceptual illustration](/images/research/V06-en.svg)

In a didactic instantiation, let $O(\omega)$ measure an outcome and $v(O(\omega),c)$ be an explicit evaluative rule in context c. No universal value function is proposed. For example, two processes may complete the same task while requiring different resources; if the evaluation criterion includes those resources, identical functional outcomes may receive different evaluations. Conversely, adding an alternative that is never used may leave the value endpoint unchanged.

Available synthetic evidence demonstrates that increased accessibility need not increase value. The subsequent causal experiment identifies a contribution to a specific continuity-of-admission endpoint under explicit conditions. The general formulation must preserve both conclusions.

## Transformational intelligence

### Making decisions with future possibilities in mind

![Research conceptual illustration](/images/research/V07-en.svg)

So far we have described how possibilities change. A different question now arises: can a decision system recognize those changes and select actions taking account of the possibilities they will open or close?

As a didactic example, imagine two actions with the same immediate outcome. One preserves alternatives for addressing a later contingency; the other removes them. Choosing the first may be consistent with a future-possibility-sensitive strategy, but observing that choice once does not establish such a mechanism. It could reflect a fixed preference.

To distinguish these explanations, the programme has developed an experimental line on action selection and future-space tracking. Its findings provide bounded mechanism, traceability and design-power evidence; general construct validation remains a scientific question.

The ability to select actions with regard to changing future possibilities is a research direction. A stable action preference may resemble intelligent navigation without tracking future space. Experimental designs must discriminate these explanations. Available evidence localizes mechanisms and discrimination boundaries without establishing a validated general capability.

## Partial identification
Exhaustive enumeration of alternatives is not universally required. Research may identify a concrete transformation, reconstruct prior state and context, specify an outcome-independent admissibility rule and reconstruct the transition. Missing information about other alternatives limits inference but does not automatically invalidate the study.

## The complete analytical chain

![Research conceptual illustration](/images/research/V08-en.svg)

$$\text{mechanism}\to(S_t,C_t)\to(S_{t+1},C_{t+1})$$

$$\to\Delta T_{\mathrm{acc}}\to\Delta Reach\to\Delta Trajectory\to Outcome\to Value$$

The first part represents modification of system conditions; the second examines analytical and evaluative consequences. Interaction is a possible explanatory mechanism, not an ontological primitive. The arrows do not assert universal causality or identify individual mediated effects.


Structural evidence distinguishes accessibility from one-step potential reachability. Rural banking evidence identifies a bounded empirical causal contribution to trajectories. Synthetic evidence identifies a bounded causal contribution of a structural intervention to continuity of admission, without separately identifying all intermediate links. The value criterion must remain independent. Empirical extension of the value link, prediction and generalization remain research questions.

## Integrated scientific glossary

| Concept | Definition and boundary |
|---|---|
| System $S$ | Minimal ontological object; its state representation is domain-dependent. |
| Context $C$ | Conditions relevant to evaluating transformations. |
| Constraints and resources $L$ | Admissibility conditions of the operationalization. |
| Transformation $\tau$ | Candidate operation distinct from state and its outcome. |
| Accessibility | Admissibility of a transformation under declared conditions before observing the outcome, expressed by $P_\tau(S,C,L)=1$. |
| Accessible space | Set of candidates satisfying that rule. |
| Accessibility change | Membership or structural change, without inherent evaluative sign. |
| Reachability (Reach) | Configurations or states attainable through admissible transitions under declared semantics and horizon. |
| Trajectory | Ordered temporal development of states and transitions; distinguish possible from realized. |
| Outcome | Observed consequence, measured independently of the accessibility definition. |
| Value | Evaluative consequence dependent on explicit criteria and context; not synonymous with outcome. |
| Transformational intelligence | Research construct concerning recognition and navigation of changing possibilities; general validity requires discriminating tests. |

With this architecture we can distinguish what each study has established and which questions remain open.

## Research sources and evidence

- [Testable concept paper](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/TCP/TGCV-EXT-TCP-001_v0.5.md).
- [Architectural research map](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.3.md).
