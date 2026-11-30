# C10-S — misión ejecutable y regla de no-dispersión

**Estado:** OPERATIVE RESEARCH-DIRECTION RECORD — 2026-11-16  
**Rama:** research/c10-s-consolidation-draft · PR #116 Draft  
**Ámbito:** exclusivamente el experimento sintético C10-S (carril S).  
**Precedencia científica:** DEC-C10-066/067, DEC-C10-095, DEC-C10-099…104, DEC-C10-103, Gates 145–154, 206–208, Paquetes A y B aceptados, maestro C10-S §§16–324 y contratos especializados vigentes.

## 1. Objeto único e invariable

**El objeto de C10-S es cerrar la materialización del mundo sintético completo y completar el software necesario para ejecutar un experimento sintético reproducible que pueda demostrar, limitar o refutar la contribución causal de la accesibilidad al Value contextual.**

El experimento debe construir mundos con verdad conocida, aplicar intervenciones diferenciadas, producir observaciones potencialmente imperfectas, impedir que el Analyzer acceda a la verdad reservada y permitir que un Evaluator independiente determine si el análisis:
- recupera la contribución causal de accesibilidad cuando el estimando está identificado;
- distingue el efecto total de asignación/paquete del efecto atribuible a accesibilidad y de vías alternativas o directas;
- detecta efectos nulos, positivos, negativos, heterogeneidad, interacciones, interferencia, falta de soporte y no-identificación;
- produce bounds o abstención cuando no existe identificación;
- conecta la contribución a accesibilidad con Outcome y Value contextual. Aplica expresamente VCONT-B1-MIN, aceptada en Gate 128: V_cont es la dimensión sintética acotada de continuidad funcional valorada desde la perspectiva B1; no equivale a Value general, beneficio neto ni a otras dimensiones no instanciadas.

El resultado no está predeterminado. C10-S debe poder producir evidencia favorable, limitante, refutatoria o no concluyente para la hipótesis causal, conforme a los estimandos y criterios preespecificados.

## 2. Qué significa mundo sintético completo

Una instancia ejecutable debe enlazar, por unidad/cluster, escenario, mundo, réplica y potencial:

X, H0, C_c, Need_preZ
→ población objetivo y asignación Z
→ política D2/B y etapas W_programmed, W_attempt, receipt, S_install
→ dependencias técnicas C_dep*
→ admisión funcional A_f*, D_f*
→ T_acc,base*, T_acc,post*, ΔT_acc*=(ΔU*, ΔR*, ΔC*, ΔX*)
→ Reach_H/Π y alternativas/rutas
→ selección/ejecución y trayectoria
→ Outcome técnico y consecuencia
→ Value contextual y sus dimensiones/horizonte.

El mismo mundo debe generar potenciales coherentes para las intervenciones/estimandos registrados. EventHistory y su adjudicación temporal producen la verdad funcional temporal; S3 proyecta esa verdad a evidencia observada sin modificarla. Generator, TruthBundle, Sealer, Analyzer y Evaluator deben intercambiar objetos/versiones compatibles. El Evaluator conserva el oráculo y potenciales reservados; el Analyzer solo recibe evidencia sellada admisible.

D2, EventHistory, S3, q_X*, g_A0/g_A1 y r_common no son módulos demostrativos aislados: deben quedar conectados en una ruta de ejecución de extremo a extremo.

## 3. Disciplina de trabajo obligatoria

1. **Implementar e integrar, no seguir reanalizando el diseño ya aceptado.** Reutilizar el maestro §§16–324, la matriz 13×52, los ledgers, los contratos, el harness, los workflows, los tests y los resultados P178 en su alcance válido.
2. No abrir nuevos Gates, micro-Gates, matrices, registros paralelos ni documentos explicativos por cada campo o función. No repetir auditorías cerradas ni reconstrucciones ya persistidas.
3. La documentación nueva solo se justifica si es estrictamente necesaria para: (a) registrar una decisión científica realmente nueva; (b) especificar una interfaz/cambio de código no determinado por contratos vigentes; o (c) registrar una ejecución, auditoría o resultado material. En los demás casos, actualizar el artefacto rector existente o el propio código/tests.
4. Ante una cuestión ya resuelta por DEC, contrato o aceptación, aplicar directamente la regla. Si el código contradice el contrato, corregir el código; no reabrir la semántica por conveniencia.
5. Elegir parámetros numéricos sintéticos explícitos y versionados cuando sean necesarios para una fixture o escenario. Distinguir parámetros de diseño/fixture de evidencia material; no presentar candidatos históricos como defaults aprobados. No mantener un parámetro eternamente abierto cuando el DGP puede fijarlo como elección sintética falsable y someterlo a sensibilidad.
6. Separar las operaciones: verdad generada, evidencia observada, análisis sellado y adjudicación. Probar la ausencia de fuga de verdad, no limitarse a afirmarla.
7. Mantener separado el carril M. Ningún roster, IAM, snapshot, credencial, evidencia real ni auditoría material es requisito para completar C10-S.
8. No confundir código escrito con código integrado, tests definidos con tests ejecutados, ni ejecución técnica con conclusión científica.

## 4. Orden de implementación por dependencias, no por Gates

La secuencia de trabajo es una ruta de ingeniería única; cada bloque debe cerrarse de forma integrada y con el mínimo de iteraciones:

**I. World builder end-to-end.** Completar el Generator sintético con población/roster, D2 por etapas, potenciales, vector completo ΔT_acc*, Reach/rutas, trayectoria, Outcome y Value contextual. Conectar EventHistory y V_cont a la verdad temporal. Hacer que los objetos sean una instancia coherente, versionada y reproducible.

**II. Intervenciones y verdad causal.** Materializar Z/ITT de paquete, las políticas conjuntas g_A0/g_A1, q_X*, soporte/factibilidad, r_common y potenciales de resultado. Calcular en el Evaluator los estimandos registrados —incluido θ_A cuando sus condiciones se cumplen— a partir de funciones del DGP, no de frecuencias de asignación ni de la salida del Analyzer.

**III. Observación y firewall.** Integrar S3 temporal (cadencia/fase, captura/ingestión, error, missingness, censura y dependencia conjunta) con Sealer y allowlist de evidencia. El Analyzer no recibe truth, potenciales, seeds reservadas, parámetros generadores ni proxies que revelen el mundo/escenario.

**IV. Analyzer y Evaluator.** Implementar estimación e identificación para los estimandos focales sobre evidencia observada; separar ITT-Z, ITT-G/efecto de paquete, efecto de intervención de accesibilidad y mediación si aplica. Incorporar positividad, confusión inducida, vías directas/colaterales, heterogeneidad, interferencia, medición y sensibilidad. El Evaluator compara con truth independiente y adjudica recuperación, bounds, abstención o no-identificación.

**V. Suite integrada y dimensionamiento.** Completar los escenarios nulos, positivos, negativos, directos, colaterales, alternativos, interacción, heterogeneidad, soporte fallido, S3 degradado, missingness, censura e interferencia. Reutilizar P177–P183, el seed-bank protocol, P178 y el paquete v2 donde correspondan; justificar N/R/MCSE para el estimando focal, sin transferir automáticamente el N=700 de P178.

**VI. Preflight y experimento.** Congelar código, configuraciones, parámetros, seeds, dependencias, contratos, hashes y criterios; ejecutar tests, primary/replay y experimento solo bajo la autorización específica que corresponda; auditar integridad y después la conclusión científica.

## 5. Criterio de finalización

C10-S no se considerará completo porque existan documentos o componentes aislados. El objeto estará logrado cuando exista un comando/protocolo reproducible que genere el mundo sintético completo, ejecute la intervención y el pipeline Generator → S3/Sealer → Analyzer → Evaluator, y entregue un paquete auditable que permita concluir, por estimando y escenario:

- contribución causal recuperada dentro de criterios preespecificados;
- contribución limitada o parcialmente identificada;
- ausencia de contribución bajo el DGP y estimando probados;
- no-identificación/abstención correctamente detectada;
- fallo de método o del experimento.

La interpretación final debe distinguir el efecto de asignación/paquete, la contribución de accesibilidad y el puente a Value contextual. No se extrapola a causalidad empírica general ni a todo TGCV sin evidencia adicional.

## 6. Estado y autorización

Esta directriz fija el propósito y la disciplina de trabajo; no modifica estimandos, DEC, DGP congelados, claim status ni Core. La autorización ya registrada en el Paquete B permite implementar y modificar código/tests del carril sintético S en esta rama research.

- implementation_authorized=true — integración y materialización de software S.
- technical_test_execution_authorized=false — autorización puntual del usuario (2026-11-18) consumida en EP-02 Run 828: compilación, dieciséis módulos y replay limpio completados; no queda autorización técnica abierta.
- workflow_dispatch_authorized=false — activación puntual realizada mediante push temporal en research; el workflow manual-only ha sido restaurado tras Run 828.
- calibration_authorized=false
- scientific_execution=false
- execution_authorized=false
- material_lane_authorized=false
- main_promotion_authorized=false

La directriz prevalece sobre la inercia conversacional: la continuidad debe recuperarse desde este registro y el código del repositorio. El siguiente trabajo es el siguiente bloque ejecutable pendiente, no otra ronda de documentación.


## 7. Reconciliación de implementación y dimensionamiento provisional — 2026-11-30

La advertencia histórica de que `vcont_integrated_harness.py` no materializa `theta_a_truth` se refiere exclusivamente al harness integrado V_cont / ITT-Z / ITT-G de Gates 87–88. El antiguo `focal_harness.py`/P178 es también un contrato separado. Ninguna de esas dos rutas debe confundirse con la ruta posterior de intervención directa `g_A`.

La ruta directa `g_A` sí materializa `ThetaAVContTruthBundle` desde las historias funcionales generadas por el DGP y compone Generator → EventHistory → S3 → Sealer → Analyzer → Evaluator. La verdad queda reservada al Evaluator; el Analyzer opera sobre evidencia sellada. La prueba `test_five_scenario_candidate_roster_runs_complete_world_nmr_capture` recorre los cinco escenarios y verifica sus verdades/respuestas de identificación. El Run #880 (commit `2ba8871dafde89da1943e052e3e2fb09073409e4`) ejecutó esta prueba dentro de la suite EP-02: 335/335 PASS en primary y 335/335 PASS en clean replay. La fixture de esa prueba es N=32, M=2, R=2; es evidencia de integración de software, no calibración ni ejecución científica.

**Decisión provisional aceptada por el usuario (2026-11-30):**
- Confianza: 95%.
- Precisión conservadora: radio Hoeffding ≤0,20 para θ_A en los cuatro escenarios identificados.
- N=738 unidades totales por mundo/escenario, distribuidas entre ambos brazos con propensión histórica p_i=0,5; no son 738 unidades por brazo.
- El escenario estructuralmente no identificado comparte N=738 por comparabilidad, pero no recibe intervalo puntual y debe producir abstención correcta.

La fórmula del Analyzer/Evaluator es `r_N = sqrt(0.5 * sum_i(width_i^2) * ln(2/alpha))`, con `width_i=q_i*(1/p_i+1/(1-p_i))`. Para `q_i=1/N`, `p_i=0,5` y `alpha=0,05`, se reduce a `sqrt(8*ln(40)/N)`; N=738 es el menor entero que satisface el objetivo. La garantía depende de la independencia entre unidades y ausencia de interferencia declaradas en los perfiles DGP, pesos q_X fijos, propensiones correctas y observación completa bajo el resultado binario [0,1]. La independencia es una hipótesis del DGP, no un resultado empírico.

Esta aceptación **no congela todavía** el roster candidato ni el diseño confirmatorio completo. M, R, MCSE de mundos externos, bancos de calibración/evaluación y preflight final permanecen abiertos. No autoriza generar bancos, calibrar, ejecutar Monte Carlo ni realizar ejecución científica. Las autorizaciones de la sección 6 permanecen sin cambios.


## 8. Diseño confirmatorio directo θ_A — preespecificación aceptada; evaluation seed bank generado y validado (2026-11-30)

El usuario aceptó el siguiente alcance acotado para la primera evaluación confirmatoria sintética del estimando directo `THETA_A_QX_GA_RCOMMON_VCONT`:

### 8.1 Escenarios y verdad DGP

Se conservan exactamente los cinco perfiles actuales de `build_theta_a_candidate_scenario_roster()`, sin ampliación:

| Scenario ID | Clase esperada | Verdad DGP / condición |
|---|---|---|
| `THETA_A_POSITIVE_V1` | IDENTIFIED | θ_A=+0.5 |
| `THETA_A_NULL_V1` | IDENTIFIED | θ_A=0 |
| `THETA_A_NEGATIVE_V1` | IDENTIFIED | θ_A=−0.5 |
| `THETA_A_ALTERNATIVE_COMMON_V1` | IDENTIFIED | θ_A=0 bajo vía alternativa |
| `THETA_A_TARGET_SUPPORT_NONIDENTIFIED_V1` | NOT_IDENTIFIED | soporte objetivo fuera del soporte fuente; abstención `TARGET_HISTORY_OUTSIDE_SOURCE_SUPPORT` |

Los escenarios positivo, alternativo y target-support comparten la familia base `THETA_A_INTERACTION_BASE_V1`; nulo y negativo mantienen familias propias. Por tanto, existen tres familias de mundos. Con M=2 se obtienen diez celdas escenario×mundo, pero seis identidades de mundo base distintas: dos por cada una de las tres familias. Los tres escenarios de la familia de interacción reutilizan, para cada M, la misma identidad y semilla de mundo; esta reutilización pareada es intencional y exigida por `validate_theta_a_seed_banks()`.

### 8.2 Dimensionamiento y asignación

- N=738 unidades fuente por mundo/escenario, **total entre ambos brazos**, no 738 por brazo.
- M=2 mundos externos fijos por escenario.
- R=1.000 asignaciones conjuntas independientes y con semillas diferenciadas por cada mundo fijo.
- La semilla/identidad del mundo permanece constante a través de R; cada R recibe su propio randomization salt y S3 seed.
- Confianza 95%; radio Hoeffding objetivo ≤0,20 en los cuatro escenarios identificados.
- El escenario no identificado mantiene N=738 por comparabilidad, pero no recibe intervalo puntual.

### 8.3 Interpretación de M y R

El contrato de mundos externos será `FIXED_FINITE_SET`: los dos mundos constituyen un conjunto finito nombrado, no una muestra IID de una población de mundos. No se calculará MCSE inferencial ni se formularán intervalos/generalizaciones entre mundos. El promedio con igual peso de M=2 será exclusivamente descriptivo.

La variabilidad de R se reportará dentro de cada mundo fijo, sin bootstrap: MCSE binomial `sqrt(p_hat*(1-p_hat)/R)` para proporciones y `sd(x_r)/sqrt(R)` para contribuciones continuas. Estas cantidades son condicionales al mundo fijo y no justifican inferencia sobre una población de mundos. El módulo nested M/R bootstrap queda expresamente excluido.

Type-I error y power permanecen `NOT_DEFINED_NO_TEST_PROCEDURE`; no se afirmarán ni inferirán sin un procedimiento formal de contraste separado.

### 8.4 Medición primaria y robustez

El análisis primario usa S3 continuo por intervalos en modo `IDEAL_PERFECT_COMPLETE`. Missingness, censura, demora, medición imperfecta y demás degradaciones S3 se mantienen como pruebas adversariales/robustez separadas; no se mezclan con el estimando primario ni alteran su denominador.

### 8.5 Reproducibilidad y límite de autorización

- Namespace determinista aceptado: `C10S-THETA-A-CONFIRMATORY-V1`.
- Baseline de código para la derivación de seeds y el DGP: `2ba8871dafde89da1943e052e3e2fb09073409e4`.
- Se utilizará únicamente el banco `evaluation`; no se planifica banco de calibración ni ajuste/tuning previo.
- El evaluation seed bank se materializó y validó en GitHub Actions Run #46342504124. El artefacto y manifiesto, sus hashes, el roster, las identidades y el baseline exacto quedan registrados en §8.10.
- El Run #880 (N=32/M=2/R=2) sigue siendo únicamente evidencia de integración de software, no ejecución del diseño N=738/M=2/R=1.000.

**Estado de preespecificación:** las reglas primarias de decisión se aceptaron el 2026-11-30 y se detallan en §8.6. No se adopta una tolerancia de point-recovery: las métricas puntuales (bias, MAE, RMSE y point-recovery) se informarán descriptivamente, sin umbrales confirmatorios. El evaluation seed bank está generado, validado y hasheado según §8.10. Esto no autoriza calibración, generación de mundos, asignaciones ni ejecución científica.

### 8.6 Reglas de decisión confirmatorias aceptadas (2026-11-30)

Las tasas se calculan y evalúan **por separado en cada mundo fijo** (R=1.000); no se agrupan los dos mundos para decidir. El promedio con igual peso de M=2 permanece descriptivo.

| Escenario | Regla de decisión por mundo |
|---|---|
| `THETA_A_POSITIVE_V1` (θ_A=+0,5) | Recuperación direccional: límite inferior del intervalo Hoeffding > 0 en al menos el 95 % de las R réplicas válidas. |
| `THETA_A_NEGATIVE_V1` (θ_A=−0,5) | Recuperación direccional: límite superior del intervalo Hoeffding < 0 en al menos el 95 % de las R réplicas válidas. |
| `THETA_A_NULL_V1` (θ_A=0) | Falsa atribución direccional (intervalo completamente por encima o por debajo de cero) en no más del 5 % de las R réplicas válidas. |
| `THETA_A_ALTERNATIVE_COMMON_V1` (θ_A=0 por vía alternativa) | Falsa atribución directa en no más del 5 % de las R réplicas válidas. |
| `THETA_A_TARGET_SUPPORT_NONIDENTIFIED_V1` | Abstención correcta con causa `TARGET_HISTORY_OUTSIDE_SOURCE_SUPPORT` en el 100 % de las R réplicas. |

La cobertura del intervalo Hoeffding y su MCSE binomial se informarán por mundo en los cuatro escenarios identificados. Para las proporciones se reportará MCSE binomial `sqrt(p_hat*(1-p_hat)/R)`; para métricas continuas, `sd(x_r)/sqrt(R)`. No se calculará MCSE inferencial entre mundos ni se aplicará bootstrap.

Las tasas de recuperación direccional y falsa atribución son **criterios operativos de rendimiento del procedimiento sobre los mundos y DGP fijados**, no una garantía derivada automáticamente del nivel nominal de cobertura Hoeffding. El incumplimiento se reportará como tal; no se cambiarán escenarios, DGP, umbrales ni denominadores después de observar resultados.

El umbral de falsa atribución no se presenta como un procedimiento formal de contraste: `Type-I error` y `power` inferenciales siguen `NOT_DEFINED_NO_TEST_PROCEDURE`. Las métricas puntuales se mantienen descriptivas; no se introduce una tolerancia de point-recovery.

La autorización local anterior, registrada en el commit `786b7e756d27e553c86495e05ca3d39ce8e4da45`, queda **supersedida** por la autorización específica §8.7 para GitHub Actions. No se ejecutará el procedimiento local.


### 8.7 Cambio autorizado de vía: GitHub Actions para evaluation seed bank (2026-11-30)

El usuario autoriza preparar y realizar **una única ejecución** del workflow específico `.github/workflows/c10-s-theta-a-evaluation-seed-bank.yml` en la rama `research/c10-s-consolidation-draft`, usando exclusivamente el código del baseline `2ba8871dafde89da1943e052e3e2fb09073409e4`.

Alcance autorizado:
- Instanciar el diseño ya aceptado: namespace `C10S-THETA-A-CONFIRMATORY-V1`, cinco escenarios existentes, N=738, M=2, R=1.000 y `FIXED_FINITE_SET`.
- Ejecutar únicamente `build_theta_a_candidate_scenario_roster()`, `build_theta_a_seed_bank(design, "evaluation")` y la validación `validate_theta_a_seed_banks((), evaluation_rows, design=design)`.
- Materializar el banco `evaluation` como artefacto de GitHub Actions y producir un manifiesto con identidades, configuración, hashes SHA-256, commit/blob del código y procedencia de la ejecución.
- No crear ni materializar el banco `calibration`.

Límites no autorizados: no invocar Generator/DGP, no generar mundos, no ejecutar asignaciones, no llamar a Analyzer/Evaluator, no calibrar, no ejecutar Monte Carlo, no iniciar el experimento científico, no modificar código científico, no escribir en `main` ni promover cambios.

La autorización de workflow dispatch es **exclusiva de este workflow y de esta única operación**; no modifica la autorización general de otros workflows de C10-S. Se consume cuando la ejecución autorizada termine o falle. Cualquier reintento requiere nueva autorización explícita. El workflow debe fallar de forma cerrada si la rama, el commit fuente, el diseño, el número de registros o la validación no coinciden con lo declarado.


### 8.8 Reautorización operativa y corrección del dispatch (2026-11-30)

Tras los Runs #46341516073, #46341850789 y #46341940398, el usuario ordenó expresamente corregir el workflow para resolver el bloqueo del formulario. Se registra una nueva autorización puntual para **un único dispatch adicional** del workflow de evaluation seed bank, exclusivamente en `research/c10-s-consolidation-draft`, bajo el mismo alcance y baseline de §8.7.

La corrección elimina el input booleano redundante `confirm_evaluation_seed_bank_generation`, que estaba llegando como `false` y bloqueaba el job antes del checkout. La protección permanece en el preflight obligatorio de rama: solo se permite `refs/heads/research/c10-s-consolidation-draft`; el checkout científico sigue fijado a `2ba8871dafde89da1943e052e3e2fb09073409e4`. La definición del workflow en `main` se actualizó únicamente para retirar el input obsoleto del formulario de dispatch y conservar la misma validación fail-closed de rama; no se modificó código científico ni se ejecutará el job desde `main`.

Esta reautorización cubre una sola ejecución del builder y validador del banco `evaluation`, y se consume cuando termine o falle. No autoriza calibración, generación de mundos, asignaciones, Analyzer/Evaluator, Monte Carlo ni ejecución científica. El siguiente dispatch debe seleccionar `research/c10-s-consolidation-draft`; el formulario ya no debe mostrar casilla de confirmación.


### 8.9 Reconciliación de cardinalidad y reautorización puntual (2026-11-30)

La cardinalidad correcta del seed bank es **10.000 registros** (5 escenarios × 1 valor N × 2 mundos M × 1.000 asignaciones R), distribuidos en diez celdas escenario×mundo y **seis identidades de mundo base**. El roster canónico define tres familias: `THETA_A_INTERACTION_BASE_V1` (positivo, alternativo y target-support), `THETA_A_NULL_BASE_V1` y `THETA_A_NEGATIVE_BASE_V1`. Los tres escenarios de la primera familia comparten intencionadamente identidad/semilla para cada M, tal como exige el validador del protocolo. La afirmación anterior de cuatro familias/ocho identidades era incorrecta y queda sustituida por esta reconciliación.

Tras el fallo del Run #46342227687, el usuario autoriza **una única ejecución adicional** del workflow de evaluation seed bank para corregir exclusivamente la aserción del workflow y su manifiesto de ocho identidades base, sustituyéndolos por seis, y generar/validar el mismo banco `evaluation`. Se mantiene sin cambios el baseline científico `2ba8871dafde89da1943e052e3e2fb09073409e4`, namespace, roster de cinco escenarios, N=738, M=2, R=1.000, `FIXED_FINITE_SET` y todas las restricciones de §8.7. No se modifica código científico ni DGP; no se ejecutan Generator/DGP, mundos, asignaciones, Analyzer/Evaluator, calibración, Monte Carlo ni ejecución científica. La autorización se consume al terminar o fallar este único intento; cualquier reintento requiere nueva autorización explícita.


### 8.10 Registro de materialización y validación del evaluation seed bank (Run #46342504124)

- Estado GitHub Actions: `completed / success`; job `Build and verify evaluation seed bank only` completado.
- Rama: `research/c10-s-consolidation-draft`.
- Commit del workflow ejecutado en Run #46342504124: `958420815c511d4273d3b89b6a3bd1be2604c38c`.
- Commit posterior que incorporó este registro a la misión: `784855a852de8278007a5fa34db5172c606138fa`.
- Baseline de código científico/protocolo: `2ba8871dafde89da1943e052e3e2fb09073409e4`.
- Protocolo: `03_EXPERIMENTS/C10-S/harness/theta_a_calibration_protocol.py`; Git blob `5076df64cb2c9a486d1855600699bcc1a824210e`; SHA-256 `bd18bd0110ea8f769427c1958af02bd44f47624a75c1cdb094532cb9b75df6da`.
- Roster: cinco escenarios; N=738; M=2; R=1.000; namespace `C10S-THETA-A-CONFIRMATORY-V1`; `FIXED_FINITE_SET`.
- Conteo validado: 10.000 registros; 2.000 por escenario; seis identidades base; 10.000 claves escenario×N×mundo×R únicas; validador independiente `validate_theta_a_seed_banks((), rows, design=design)` completado.
- Archivo payload: `evaluation_seed_bank.jsonl`, 7.363.784 bytes; SHA-256 `c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6`.
- Manifiesto: `manifest.json`, 4.193 bytes; SHA-256 `d628cfe31f6aa822dedc558dc7ad274dc5d53697ef09ec574a8265844aa7ccc1`.
- Artefacto GitHub Actions ID `15341979150`, nombre `c10s-theta-a-evaluation-seed-bank-46342504124-1`, ZIP 709.053 bytes; digest GitHub y SHA-256 recalculado `1daf5eb622c04b623f3869b71d118fe423091a5b6b50706554e2fc2bdc00aa8f`. Se descargó el ZIP y se verificaron sus dos miembros, conteo de filas y hashes internos contra el manifiesto.
- Scope declarado y confirmado: solo derivación y validación de seeds del banco `evaluation`. No se generaron mundos, no se ejecutaron asignaciones, Analyzer/Evaluator, calibración, Monte Carlo ni ejecución científica.

**Límite:** este PASS acredita materialización, identidad, integridad y validación estructural del banco de seeds. No acredita ejecución del DGP, desempeño del estimador, calibración, resultados confirmatorios ni cierre de C10-S. Cualquier operación posterior conserva sus propias autorizaciones explícitas.


### 8.11 Integrity preflight and execution-package implementation status (2026-11-30)

**Disposition: BLOCKED_PENDING_TECHNICAL_SUITE_AND_RUNTIME_PREFLIGHT.** The evaluation bank is independently verified. The runner, world-cache path, decision rules and a six-partition GitHub Actions workflow are now authored on the research branch. They have not yet been executed or technically validated. No synthetic world, assignment, Analyzer/Evaluator call, calibration, Monte Carlo or scientific execution has been run under this implementation.

#### 8.11.1 Historical finding and corrected cost model

The initial source review understated the repeated materialization. The prior execution path performed three generator invocations per assignment:

- one simple `SyntheticWorldBuilder.generate()` in `build_fixture()`;
- one `generate_complete_with_trajectories()` in `materialize_c10s_complete_world_from_dgp()`;
- a second `generate_complete_with_trajectories()` in the lower-level `materialize_c10s_complete_world()`.

For 10,000 assignments this was 10,000 simple world generations plus 20,000 complete world/trajectory generations. This correction supersedes the earlier 20,000-total count.

#### 8.11.2 Authored implementation — not yet executed

1. **One immutable base-world bundle per shared world-family×M.** `c10s_world_pipeline.py` now accepts an optional prebuilt four-part bundle (world, structural pairs, reachability and trajectories) at both DGP and lower-level composition boundaries. It validates world identity, configuration/seed/D2 fingerprints, structural-pair coverage, reachability and trajectory bindings before reuse. The DGP entrypoint passes the same bundle to the lower-level composer rather than regenerating it.

2. **R-specific fixture reuse.** `ThetaACalibrationDGPFactory` now caches the immutable world bundle by world-family×N×M and scenario fixture by scenario×N×M. Across R, it replaces only the assignment randomization salt, run identity and S3 seed map. The frozen bank therefore maps to six intended base-world materializations across the six world-family×M partitions. Runtime enforcement requires exactly one materialization per partition and six after full aggregation. This is an authored invariant, not yet a tested result.

3. **Manifest-bound confirmatory runner.** New `theta_a_confirmatory_runner.py`:
   - verifies the exact §8.10 ZIP, manifest, payload hashes, source baseline, workflow provenance, five-scenario roster and complete N×M×R seed plan;
   - defaults to read-only preflight; scientific execution is guarded by both an explicit API authorization argument and `--confirm-scientific-execution`;
   - executes one world-family×M partition at a time and aggregates exactly six partition outputs;
   - serializes canonical replicate JSONL, descriptive summaries, per-world decisions, provenance manifest and run metadata; deterministic result-file hashes are exposed for a later replay comparison.

4. **§8.6 decision adjudication.** The runner implements, separately for each fixed M:
   - positive: Hoeffding lower bound > 0 in at least 95% of planned R;
   - negative: Hoeffding upper bound < 0 in at least 95% of planned R;
   - null: interval excludes zero in either direction in no more than 5% of planned R;
   - alternative-common: the same interval-excludes-zero event, confirmed by the user on 2026-11-30, in no more than 5% of planned R;
   - nonidentified: exact `NOT_IDENTIFIED` abstention with `TARGET_HISTORY_OUTSIDE_SOURCE_SUPPORT` in 100% of planned R.

   Planned R is the denominator; missing/nonidentified intervals in identified scenarios make the relevant decision `NOT_EVALUABLE`, rather than silently changing the denominator. Binomial MCSE is reported per world for decision proportions and interval coverage. Continuous within-world metrics report `sd(x_r)/sqrt(R)`; point RMSE uses an explicitly labelled delta-method MCSE from MSE. No between-world MCSE or bootstrap is used. Type-I error and power remain `NOT_DEFINED_NO_TEST_PROCEDURE`.

5. **Six-way execution route.** New `.github/workflows/c10-s-theta-a-confirmatory-execution.yml` defines six world-family×M jobs, up to six in parallel, each with a 180-minute timeout, followed by strict partition reconciliation. The dispatch confirmation defaults to false. The workflow file currently exists only on the research branch; because GitHub manual dispatch requires the workflow to exist on the default branch, it is not yet a launchable workflow from the Actions UI. No change has been made to `main`.

6. **Technical regression scope.** New `test_theta_a_confirmatory_runner.py` covers the five decision classes, the alternative/null event equivalence, strict planned-R fail-closed behaviour, report-only coverage and the execution guard. The existing technical workflow now includes this module in a seventeen-module primary suite and clean replay.

#### 8.11.3 Independent seed-bank audit

Run #46342504124 was independently inspected through GitHub: completed/success, exact source baseline `2ba8871dafde89da1943e052e3e2fb09073409e4), artifact ID `15341979150`. The ZIP was downloaded and inspected. Its SHA-256 `1daf5eb622c04b623f3869b71d118fe423091a5b6b50706554e2fc2bdc00aa8f` matches GitHub's artifact digest; its JSONL and manifest hashes match §8.10. Independent archive inspection confirmed 10,000 rows, 2,000 per scenario, ten scenario×M cells, six world-family×M base identities, 10,000 unique assignment salts and 10,000 unique S3 seeds.

#### 8.11.5 Dispatch-gate historical correction (2026-11-30)
#### 8.11.6 Technical-suite regression diagnosis and correction (2026-11-30)
#### 8.11.7 Cached trajectory configuration regression and correction (2026-11-30)

Run #884 (`46347863131`) passed dispatch, pinned runtime, dependency installation, primary/replay materialization, compilation and clean-boundary checks, then ran 340 tests with one failure: `test_d2_trajectory_execution_explicitly_drives_b1_vcont_history` expected `EXECUTION_FAILED` for Z=1 but received `COMPLETED`. The assertion did not expose a production exception; the pipeline was using a trajectory bundle generated earlier with the cached world. The fixture deliberately overrides `trajectory_config.route_execution_probability` to zero for `ROUTE-FOCAL`, but `ThetaACalibrationDGPFactory.run_pipeline` passes the cached four-part world bundle, including stale trajectories, to the pipeline. Before correction, the prebuilt path reused that trajectory bundle without regenerating it from the current trajectory configuration. Thus the execution-probability intervention was silently ignored.

Corrected in research commit `bb89e8ad0b836fccb6d9d45832e64095316c7f19`: when a prebuilt bundle is supplied, `materialize_c10s_complete_world_from_dgp` reuses the immutable world, structural pairs and Reach result, but recomputes potential trajectories using `evaluate_d2_potential_trajectories(prebuilt_world, reachability, reach_config, trajectory_config)` before continuing. This preserves the intended world cache and avoids rebuilding N-unit worlds, while ensuring the current trajectory configuration governs execution outcomes. The existing failing integration test is the direct regression test for this behavior. The 340-test primary run had one failure; replay was correctly skipped. Artifacts: manifest `15345006725` (SHA-256 `d4ddfbfc13ff5ed9ba269a346a50a9134747afd210e206c023b9958459affd72`), payload `15344951941` (SHA-256 `561f62d83fa6e1efaba53002a6182a082b835e71ae9d4693c9c7a11592153374`). No N=738 confirmatory worlds or assignments were generated. Existing technical-only authorization remains limited to the seventeen-module suite and replay; rerun required to establish PASS.


Run #883 (`46347423696`) reached the seventeen-module suite after dispatch, dependency installation, primary/replay materialization, compilation and clean-boundary assertions all passed. The primary suite ran 340 tests and failed with 15 errors, all in `test_c10s_world_pipeline_integration`, sharing one root exception: `UnboundLocalError` for `builder` at `c10s_world_pipeline.py:300` when evaluating complete V_cont truth. The prebuilt-world optimization introduced in commit `efe6118b71a7ced5899aa1c516742a360fdbf33a` made `builder` conditional on fresh world generation, although the builder is also needed as a truth evaluator when a prebuilt bundle is supplied. Corrected in research commit `a67fc75aa6b72cf03525e48a256443ae081ce9df`: instantiate the builder in both branches; only call world generation when no prebuilt bundle is supplied. This preserves bundle reuse and does not regenerate worlds.

Historical comparison: the earlier sixteen-module Run #879 (`46334299440`) failed on a different D2 sealed-S3 manifest/Analyzer identification contract mismatch (one error); Run `46336009248` had a related but distinct sealed-manifest roster/grid/monitor mismatch (one error). Those were resolved by intervening integration changes, and Run #880 (`46336468141`) passed all 335 tests in both primary and replay, including the complete-world integration module. Thus the current `builder` exception is not the earlier S3/Analyzer failure recurring; it is a new regression introduced by prebuilt-bundle reuse after that sixteen-module PASS.

Run #883's replay was skipped because primary failed; artifacts were published for audit (manifest artifact `15345230502`, payload artifact `15344597139`). No worlds were generated by the confirmatory runner and no assignments were executed. The existing user authorization for the seventeen-module technical suite and clean replay remains limited to that technical validation. The next permitted action is to rerun that suite after the minimal fix, then audit primary and replay artifacts. Scientific evaluation remains separately unauthorized.


Runs #46346450068 and #46346570656 were both skipped because the workflow_dispatch boolean input `confirm_synthetic_test_execution` was false at job-condition evaluation. This is the same known GitHub Actions dispatch-form failure previously encountered by the evaluation seed-bank workflow. The historical correction was to remove the redundant boolean input and move the restriction to a fail-closed branch-validation step, as in commit `9e08b720f048f3a03ed6ba7dff9ea6f1350f4e19`. The focal technical-test workflow now follows that proven pattern: workflow_dispatch-only trigger, job gated on event type, and first step requires exactly `refs/heads/research/c10-s-consolidation-draft`. Because GitHub requires a manually dispatched workflow to exist on the default branch, the same dispatch-only/branch-validation shim was applied to the default-branch copy in commit `0b58014e32511344789bf6d3f05248f4e0fb97f5`; its legacy sixteen-module body is not the selected execution source when dispatching the research branch, whose seventeen-module workflow is commit `2eead4418e66733677d459366c51de6f242cd786`. No scientific code, DGP, runner, or confirmatory workflow was changed on `main`. The manifest records the prior explicit user authorization and exact technical-only scope. Both workflow copies were re-read after their commits; no workflow run has yet tested the correction. The next dispatch must target the research branch. A wrong-branch dispatch fails before checkout/tests. No synthetic world or assignment execution is part of this suite.

#### 8.11.4 Current gates and authorization boundary

| Gate | State |
|---|---|
| Evaluation-bank identity/integrity | `PASS — independently verified` |
| World-bundle reuse and R fixture cache | `IMPLEMENTED — untested` |
| Manifest-bound runner and output serialization | `IMPLEMENTED — untested` |
| §8.6 decision rates and within-world MCSE | `IMPLEMENTED — untested` |
| Seventeen-module primary suite + clean replay | `AUTHORIZED — dispatch pending after workflow-gate correction` |
| Six-partition runtime / ≤3-hour performance | `NOT_ESTABLISHED` |
| Primary scientific execution | `NOT_AUTHORIZED` |
| Scientific replay and final audit | `NOT_AUTHORIZED` |

The user explicitly authorized the seventeen-module technical suite and clean replay on 2026-11-30. Runs #46346450068 and #46346570656 were both `SKIPPED` before any test step because the boolean `confirm_synthetic_test_execution` dispatch input evaluated false. Historical reconstruction found the same defect and its accepted correction in seed-bank workflow commit `9e08b720f048f3a03ed6ba7dff9ea6f1350f4e19`. The research-branch technical workflow now uses that proven pattern in commit `2eead4418e66733677d459366c51de6f242cd786`; the default-branch copy received only the required workflow-dispatch/branch-validation shim in commit `0b58014e32511344789bf6d3f05248f4e0fb97f5`, while retaining its legacy sixteen-module body. This does not broaden authorization: the next permitted operation remains only the seventeen-module technical suite and clean replay, and only on `research/c10-s-consolidation-draft`. It must not invoke the confirmatory runner, generate N=738 worlds, or execute assignments. After a technical PASS, perform a read-only preflight of the dispatch path and review the performance/runtime boundary. The primary 10,000-assignment evaluation remains a separate scientific operation requiring new, explicit user authorization. A scientific replay and final audit remain subsequent gates. No calibration bank, calibration, Monte Carlo sizing, nested bootstrap or scientific execution is authorized by this record.

Implementation commits on `research/c10-s-consolidation-draft` include pipeline bundle reuse `efe6118b71a7ced5899aa1c516742a360fdbf33a`, DGP fixture caching `79393337723775c166f3fcdfc1e8fa18ea55c5e6`, runner/partition aggregation and removal of the unpartitioned execution path through `55c41219c71cc5f54460309db5671b0307112bba`, focused tests `bbe5a6415af3e42f8498ef3dfe992f2c3dab043f`, seventeen-module technical workflow with fail-closed default `07b1632789545d0d87a5a7b3643fea8749e6b2ed`, and the research-branch execution workflow `b0107357ea6e62f1bcbf9ea41e683090baa8a72f`. These commits are implementation records only; they are not test or execution evidence.


## 8.12 Technical-suite closure, read-only seed-bank preflight and bounded-reference decision propagation status (2026-11-30)

This section supersedes only the stale current-gate statements in §8.11.4. Historical run records and prior authorizations remain unchanged.

### 8.12.1 Technical suite and replay — PASS

GitHub Actions Run #885 (46348442519) completed successfully on research/c10-s-consolidation-draft, exact source commit c5c3f8db0247d853ca96f011191bb275632e4330.

- Seventeen-module primary suite: **340/340 PASS**, 53.903 s.
- Clean replay of the same seventeen-module suite: **340/340 PASS**, 54.210 s.
- The cached-trajectory regression test test_d2_trajectory_execution_explicitly_drives_b1_vcont_history passes in both executions.
- The five-scenario complete-world N×M×R capture integration test passes in both executions.
- Primary/replay source materializations were asserted equivalent; compilation, dependency lock, branch guard and bytecode-clean checks passed.
- Payload artifact ID 15344674596, SHA-256 6922b83bf3489cb245541037a97d0aaadc42863ed026b62bde09dd09bb646f47.
- Manifest artifact ID 15345720408, SHA-256 b72a181b53f646d390a9072cad0dc6fb2c587a5ab40d5d94ac40cfd6613143e0.

**Interpretation:** this closes the authorized technical software-contract suite and replay only. The manifest's consumption=not_observed caveat remains: materialization/inventory does not prove individual file consumption. No confirmatory DGP world, N=738 assignment, Analyzer/Evaluator production run, calibration, Monte Carlo or scientific execution was performed.

### 8.12.2 Read-only evaluation-bank preflight — PASS, bank integrity scope only

GitHub Actions Run 46351890174 completed successfully:

- Workflow: .github/workflows/c10-s-theta-a-preflight-launch.yml.
- Branch: research/c10-s-consolidation-draft.
- Exact source commit: d4456545b03eae03293af2e4bd6becc010bd81a1.
- Branch validation, exact checkout, CPython 3.12 setup, hash-locked EP-02 installation, exact evaluation-bank artifact download, runner --preflight-only validation and report upload: all PASS.
- Preflight report artifact ID 15346159009, SHA-256 bd51008da41f5de1d8e1db0ed175e52e9adcc0d80303dcbd149aa7cdb8e1646c.

This confirms the frozen evaluation-bank ZIP, manifest, payload, roster and 10,000 planned assignment rows pass the runner's existing read-only integrity checks. It does **not** execute those assignments or generate confirmatory worlds. This run is not yet a decision-bound preflight for DEC-C10-S-THETAA-REF-001, because the runner and its preflight report schema do not yet bind that Decision Record or its scope label.

### 8.12.3 Canonical bounded-reference decision adopted; propagation remains incomplete

Canonical main now contains:

- 00_GOVERNANCE/SIP/DEC-C10-S-THETAA-REF-001_BOUNDED_REFERENCE_DGP.md, status ACCEPTED — BOUNDED REFERENCE-CASE EXCEPTION ONLY.
- §11 in C10_S_AB_RESIDUAL_INPUT_CLOSURE_LEDGER_DRAFT_001.md, preserving broader AB-06/07 inputs and evidence as OPEN.

The accepted scope is BOUNDED_SYNTHETIC_REFERENCE_CASE, limited to the five declared scenarios, two fixed worlds, N=738, M=2, R=1,000, the direct-g_A estimand THETA_A_QX_GA_RCOMMON_VCONT, B1 scalar VCONT and primary IDEAL_PERFECT_COMPLETE S3. No broader AB closure or inference to general Value or causal ΔT_acc → ΔV is permitted.

A fresh source inspection identifies a remaining propagation gap:

1. This mission does not yet record DEC-C10-S-THETAA-REF-001 or the scope label.
2. theta_a_confirmatory_runner.py does not yet bind the decision ID/scope in its preflight report, partition manifests or final result-package manifest.
3. The frozen seed-bank ZIP's embedded manifest.json predates the decision and does not contain its ID/scope. Modifying the embedded manifest would change the frozen ZIP and manifest hashes, violating the decision's requirement not to alter the seed bank.
4. The preflight workflow therefore verifies the old frozen bank correctly but cannot yet establish that the bank is explicitly bound to the newly adopted bounded-reference decision.

### 8.12.4 Minimum non-destructive reconciliation proposed

Preserve the existing seed-bank ZIP, JSONL, embedded manifest, artifact ID and all three hashes unchanged. Do not regenerate or rewrite the seed bank.

Use a separate, versioned **decision-binding sidecar** on the research branch. It should bind, by exact identity:
- DEC-C10-S-THETAA-REF-001 and BOUNDED_SYNTHETIC_REFERENCE_CASE;
- canonical decision-record path and blob/commit identity;
- seed-bank artifact ID 15341979150, ZIP SHA-256 1daf5eb622c04b623f3869b71d118fe423091a5b6b50706554e2fc2bdc00aa8f, embedded manifest SHA-256 d628cfe31f6aa822dedc558dc7ad274dc5d53697ef09ec574a8265844aa7ccc1, and payload SHA-256 c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6;
- source baseline 2ba8871dafde89da1943e052e3e2fb09073409e4, protocol blob 5076df64cb2c9a486d1855600699bcc1a824210e, and exact runner/protocol commit identities;
- the fixed five-scenario, N/M/R, estimand, measurement and interpretation boundaries in the canonical decision.

After a separate explicit implementation authorization, the minimal runner change would validate this sidecar read-only and propagate its decision ID/scope into preflight, partition and final result manifests. The seed-bank archive itself remains byte-identical. The mission and result schema would be updated in the same research-branch change. A new read-only preflight would then validate both the original bank and the sidecar against the canonical decision.

This is a proposed technical resolution of the manifest-binding constraint, not an implemented change or an authorization. The earlier implementation_authorized=true entry in §6 refers to the historical Package B synthetic-software implementation scope; it does not authorize the new decision-binding propagation work, which is expressly outside the current DEC authorization boundary.

### 8.12.5 Current gate and authorization

| Gate | State |
|---|---|
| Five-scenario DGP / runner technical suite + clean replay | PASS — 340/340 primary and replay |
| Frozen evaluation seed-bank integrity | PASS — read-only preflight Run 46351890174 |
| Canonical bounded-reference decision | ACCEPTED on main |
| Mission propagation of decision/scope | OPEN |
| Runner/preflight/result-manifest decision binding | OPEN — implementation not authorized |
| Seed-bank decision binding without changing frozen bytes | OPEN — sidecar proposed |
| Decision-bound read-only preflight | NOT RUN |
| Confirmatory world generation / 10,000 assignment execution | NOT AUTHORIZED |
| Scientific execution | NOT AUTHORIZED |
| Scientific replay / final audit | NOT AUTHORIZED |

scientific_execution=false  
execution_authorized=false  
implementation_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13 Decision-binding sidecar implementation — authorized scope completed; preflight pending (2026-11-30)

This section supersedes the proposed/not-authorized implementation status in §§8.12.4–8.12.5. It does not authorize or report scientific execution.

### 8.13.1 Authorization and implementation scope

The user explicitly authorized the bounded implementation on 2026-11-30: create a decision-binding sidecar; make the runner validate it read-only; propagate decision identity into preflight, partition and final result manifests; update the relevant workflows and mission; then run a new read-only preflight. The authorization explicitly excluded DGP, estimator, scenarios, seed-bank contents, N/M/R, assignment execution and scientific execution.

### 8.13.2 Sidecar and exact identities

Created research-branch sidecar:

`03_EXPERIMENTS/C10-S/harness/c10s_theta_a_decision_binding_v1.json`

It binds:
- canonical Decision Record `DEC-C10-S-THETAA-REF-001`, path `00_GOVERNANCE/SIP/DEC-C10-S-THETAA-REF-001_BOUNDED_REFERENCE_DGP.md`, decision commit `2faf2de48cd8bf13f577dd89913214bf3952753e`, decision blob `81f32aabddb1ff943801f63c041c481d2540032f`;
- scope `BOUNDED_SYNTHETIC_REFERENCE_CASE`;
- frozen seed-bank artifact ID `15341979150`, originating Run `46342504124`, ZIP SHA-256 `1daf5eb622c04b623f3869b71d118fe423091a5b6b50706554e2fc2bdc00aa8f`, embedded manifest SHA-256 `d628cfe31f6aa822dedc558dc7ad274dc5d53697ef09ec574a8265844aa7ccc1`, payload SHA-256 `c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6`, and 10,000 rows;
- source baseline `2ba8871dafde89da1943e052e3e2fb09073409e4` and protocol Git blob `5076df64cb2c9a486d1855600699bcc1a824210e`, with the current protocol file itself checked against that blob;
- DGP implementation `theta_a_calibration_dgp.py`, commit `79393337723775c166f3fcdfc1e8fa18ea55c5e6`, blob `ca48e92fd06831e80798a1928694b43399356e40`;
- world-pipeline implementation `c10s_world_pipeline.py`, commit `bb89e8ad0b836fccb6d9d45832e64095316c7f19`, blob `56ef585f0c96141f415a05e84538cefd70761c87`;
- exact runner implementation commit `973a1c6c80c62e1bbd1ecc6c488f13b811cd40de` and runner Git blob `0c9b377691136d415eb26c4a23e0ccf96646eecb`;
- five fixed scenarios, N=738, M=2, R=1,000, 95% confidence, estimand `THETA_A_QX_GA_RCOMMON_VCONT`, B1 scalar VCONT, primary `IDEAL_PERFECT_COMPLETE` S3 and `FIXED_FINITE_SET` world sampling;
- AB-06/07 remain OPEN for broader material-system claims; no general Value, transportability, causal ΔT_acc→ΔV or empirical-calibration claim.

The sidecar is external to the frozen seed-bank ZIP. The original ZIP, embedded manifest, JSONL payload, artifact identity and hashes have not been rewritten or regenerated.

### 8.13.3 Runner and manifest propagation

Runner `theta_a_confirmatory_runner.py` now requires `--decision-binding-sidecar` for preflight, each confirmatory partition and aggregation. It validates:
- sidecar schema and exact canonical decision path/commit/blob/status/scope;
- exact frozen seed-bank artifact identity and ZIP/manifest/payload hashes/row count;
- source baseline and the current protocol file blob;
- exact current DGP factory and world-pipeline file blobs, each bound to its recorded implementation commit;
- current runner Git blob against the sidecar's runner implementation identity;
- exact five-scenario/N/M/R/estimand/outcome/S3 design;
- explicit interpretation limits preserving broader AB-06/07 OPEN status.

The runner adds the validated decision binding and sidecar SHA-256 to:
- read-only preflight report (schema `TGCV-C10S-THETA-A-READ-ONLY-PREFLIGHT-2`);
- each partition manifest (schema `TGCV-C10S-THETA-A-CONFIRMATORY-PARTITION-2`);
- final result manifest (schema `TGCV-C10S-THETA-A-CONFIRMATORY-RESULT-PACKAGE-2`).

Partition aggregation rejects any partition whose decision binding differs from the current canonical sidecar.

Implementation identities:
- runner commit `973a1c6c80c62e1bbd1ecc6c488f13b811cd40de`, blob `0c9b377691136d415eb26c4a23e0ccf96646eecb`;
- focused tests commit `c4de9e03378240669c45ab9372b63bad30451752`, blob `f139fcf809b6ff80eebf15320580259ac58e833f`;
- sidecar commit `70fcdac8dbd8e6474705affd5a3f27adedc0b26d`, blob `b059efc0938b4c35685043b9010d5a5bb2b9f293`.

Four focused unit tests were added for exact sidecar acceptance, scope/bank drift rejection, runner-blob drift rejection and DGP/world-pipeline drift rejection. The validator also checks the current protocol file against the frozen protocol blob. These tests are implemented but have not yet been executed.

### 8.13.4 Workflow propagation

The read-only preflight workflow was updated identically on main and research branch (workflow blob `125a7a240e47e991230fb909431dec3c7e35a142`):
- main workflow commit `a158c73f7ce47ce70e00258b94dc020f294efa5b`;
- research workflow commit `eb948ba4ae1bcb1c93b7ce7081230ffcfa7036f1`.

It now runs the focused `test_theta_a_confirmatory_runner` unit suite, then performs the existing read-only seed-bank verification with the exact decision-binding sidecar, and uploads the enriched preflight report. It does not invoke partition execution.

The research-branch confirmatory workflow now passes the same sidecar to each partition and to aggregation (workflow commit `aff2825cd89fbbc981bc7249c4bbb4647288af4f`). This is wiring only: the existing explicit boolean confirmation remains false by default; no dispatch or scientific execution has been authorized. No change was made to main's scientific workflow availability.

### 8.13.5 Current gates

| Gate | State |
|---|---|
| Canonical bounded-reference decision | ACCEPTED on main |
| Frozen seed bank and original hashes | PRESERVED — unchanged |
| Decision-binding sidecar | IMPLEMENTED |
| Runner sidecar validation and manifest propagation | IMPLEMENTED |
| Focused sidecar unit tests | IMPLEMENTED — NOT YET EXECUTED |
| Read-only workflow updated on main and research | IMPLEMENTED |
| Confirmatory workflow partition/result binding | IMPLEMENTED — NOT AUTHORIZED FOR DISPATCH |
| Decision-bound read-only preflight | PENDING USER DISPATCH |
| Confirmatory worlds / 10,000 assignments | NOT AUTHORIZED |
| Scientific execution | NOT AUTHORIZED |

**Next operation:** user dispatches the updated read-only preflight workflow on `research/c10-s-consolidation-draft`. Audit the focused tests and enriched report, including the sidecar SHA and all frozen seed-bank hashes. If any identity check fails, stop and correct only the technical binding. Do not dispatch the confirmatory execution workflow.

`scientific_execution=false`  
`execution_authorized=false`  
`seed_bank_regeneration_authorized=false`


## 8.13.6 First decision-bound preflight attempt — test-fixture defect and correction (2026-11-30)

GitHub Actions Run 46354749841 executed on research/c10-s-consolidation-draft at source commit d57691fb9c98e4f1127b025193dd421f0166e2de and failed in the focused unit-test step before downloading the seed-bank artifact or invoking runner preflight.

- Branch guard, exact checkout, CPython 3.12.16 setup and hash-locked EP-02 dependency installation passed.
- Four decision-binding tests errored because the test module's fixture helper referenced DGP/world-pipeline identity constants that were not imported; the acceptance test also passed undefined local DGP/pipeline variables.
- The remaining five tests in the module passed.
- The bank download, read-only runner validation and report upload were skipped. No confirmatory worlds or assignments were generated or executed.

Corrected only 03_EXPERIMENTS/C10-S/harness/test_theta_a_confirmatory_runner.py in commit 8232f2193836ed061caa51dd18d618ea41234553: import the already-frozen DGP/world-pipeline identity constants and use the repository's exact DGP/pipeline source files in positive fixture validation; drift tests use mutated temporary copies. No runner, sidecar, DGP, pipeline, protocol, bank, workflow or scientific definition was changed.

The main and research preflight workflow files were independently re-read and are byte-identical (blob 125a7a240e47e991230fb909431dec3c7e35a142). The canonical decision record on main remains byte-identical to the sidecar's recorded blob 81f32aabddb1ff943801f63c041c481d2540032f.

Current state: test-fixture correction IMPLEMENTED — NOT YET EXECUTED; decision-bound read-only preflight PENDING; seed-bank integrity from prior Run 46351890174 remains PASS within its earlier scope only. The next operation is a new workflow_dispatch on research/c10-s-consolidation-draft, followed by audit of all focused tests, sidecar validation, original frozen-bank hashes and report artifact. Scientific execution remains unauthorized.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.7 Decision-bound read-only preflight PASS — Run 46355074620 (2026-11-30)

GitHub Actions Run 46355074620 completed successfully on research/c10-s-consolidation-draft at commit 70ef430f691792c7c5f70687c4c19f98757210c9.

- Branch guard, exact checkout, CPython 3.12.16 and hash-locked EP-02 dependencies: PASS.
- Focused runner test module: 9/9 PASS, including exact decision/sidecar acceptance and rejection of scope, seed-bank, runner, DGP and pipeline drift.
- Exact frozen evaluation seed-bank artifact downloaded: PASS.
- Runner `--preflight-only`: PASS; canonical Decision Record identity and BOUNDED_SYNTHETIC_REFERENCE_CASE scope accepted.
- Seed bank: 10,000 rows, 5 scenarios, N=738, M=2, R=1,000; ZIP SHA-256 1daf5eb622c04b623f3869b71d118fe423091a5b6b50706554e2fc2bdc00aa8f; manifest SHA-256 d628cfe31f6aa822dedc558dc7ad274dc5d53697ef09ec574a8265844aa7ccc1; payload SHA-256 c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6.
- Decision binding: DEC-C10-S-THETAA-REF-001; scope BOUNDED_SYNTHETIC_REFERENCE_CASE; sidecar SHA-256 c09cdbb95d4c7b7cdda383875a7668718bbf4f6144a8f59b8872108c18644694; canonical decision blob 81f32aabddb1ff943801f63c041c481d2540032f.
- Runner report explicitly states execution_performed=false and scientific_execution_authorized=false.
- Report artifact ID 15348121116; artifact name c10s-theta-a-read-only-preflight-70ef430f691792c7c5f70687c4c19f98757210c9-46355074620; artifact digest sha256:4bd70eedf1942a24a72bba2378b306fa16625585e6d1bc291d3dcf168f1b06ef.

This PASS validates test-level decision binding and read-only input/identity integrity. It does not execute worlds, assignments, calibration or confirmatory analysis, and it does not grant scientific authorization. The previous technical suite PASS (Run 46348442519 / 340 primary and 340 replay tests) remains separate evidence for the 17-module integration harness; it is not replaced by this focused nine-test run.

Current state: decision-bound read-only preflight PASS; confirmatory scientific execution NOT AUTHORIZED. Any execution requires a separate explicit authorization after canonical governance and execution-workflow checks.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.8 Confirmatory workflow runtime compatibility repair — implementation only, not dispatched (2026-11-30)

Following the successful read-only decision-bound preflight (Run 46355074620), inspection of the research confirmatory workflow found stale action commit references and a Python patch-version pin that did not match the validated preflight environment. The workflow was updated in research only:

- commit `8afd05a3edd73874a4c179d626049eca981068d7` aligned checkout/setup-python/upload/download-artifact actions to the same supported major-version references used by the passing preflight workflow and changed Python `3.12.10` to `3.12`;
- a subsequent documentation-only workflow label correction names CPython 3.12 accurately (see branch head after this entry).

Post-change inspection confirms the workflow still has `workflow_dispatch` only; the scientific confirmation input remains required with default `false`; both execution and aggregation jobs remain gated on `inputs.confirm_scientific_execution == true` and the exact research branch; the six-partition matrix is unchanged; the canonical decision-binding sidecar is passed to partition execution and aggregation. No DGP, estimator, roster, seed, design, runner, bank or scientific criterion was changed. No workflow dispatch, world generation or assignment execution was performed.

This is a runtime-compatibility workflow repair, not validation of the confirmatory execution workflow itself. A separate technical-only workflow validation (without setting the scientific confirmation input true) is still required before any execution authorization is considered. The read-only decision-bound preflight Run 46355074620 remains PASS. Scientific execution remains unauthorized.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.9 Dedicated read-only technical-validation launcher for confirmatory workflow (2026-11-30)

Following explicit authorization to validate the confirmatory workflow technically without generating worlds or executing assignments, a dedicated workflow-dispatch launcher was added:

- `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml` on `main` commit `c017857f4f20dd3d7c6c62fe67d48201ce6f8b6e`;
- identical file on `research/c10-s-consolidation-draft` commit `63ecd284edafa0e836195e4beea4287f96bee2cd` (same blob SHA `52fb2008ca1716c3b74b0aa8fd524f87873e15ce`).

The launcher is workflow_dispatch-only and contains no scientific execution or partition/aggregation job. It requires the selected ref to be exactly `research/c10-s-consolidation-draft`, checks out the dispatched commit, installs the existing hash-locked C10-S dependencies, statically checks the confirmatory workflow's false-by-default authorization input, execution/aggregation gates and six-partition roster, runs the nine focused decision-binding tests, downloads the exact frozen evaluation bank, invokes the runner only with `--preflight-only`, and uploads the read-only report.

The confirmatory execution workflow remains research-only and contains only `execute-partition` and `aggregate-results` jobs. Its `confirm_scientific_execution` input remains required/default false; both jobs require the explicit true input and exact research branch; six partitions and max-parallel 6 are unchanged; runner commands continue to require `--confirm-scientific-execution` for partition execution. The attempted inline validation job was removed from that workflow and relocated into the separate read-only launcher, avoiding an additional job in the scientific workflow.

The main-branch change is limited to this dispatch launcher; no scientific code, DGP, estimator, sidecar, seed bank, protocol, thresholds, scenarios, N/M/R or confirmatory execution workflow was added to or changed on main. The research confirmatory workflow's current blob is `ab9c4e81b46fc87e3953b456d4528fe7d960f95c`; it remains unexecuted after this modification.

**Current state:** technical-validation launcher IMPLEMENTED and independently checked byte-identical across main/research; technical-validation run NOT YET EXECUTED. No worlds, assignments, calibration or confirmatory analysis have been run. A new workflow_dispatch of the dedicated technical-validation launcher on the research branch is the next operation. Scientific execution remains unauthorized.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.10 Repair of technical-validation workflow dispatchability (2026-11-30)

Following the operator's report that the workflow appeared in Actions but the push-created runs failed before any job was instantiated, the existing `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml` was simplified in place. The prior version used an embedded Python heredoc inside a YAML block scalar for static workflow inspection. The replacement removes that nested heredoc and uses straightforward Bash `grep`/count assertions; it also gives the job a simple stable ID (`validate`) and explicitly declares `shell: bash` on multi-line shell steps.

The corrected file is byte-identical across branches (blob SHA `1a81c3c59ae5176f00972171edaed56d5aa1341c`):

- `main`: commit `c25901c642508eec03713c8779b8f243effc57b1`;
- `research/c10-s-consolidation-draft`: commit `edc71cf1c68210c20b36b5288546f818511fbe67`.

The workflow remains `workflow_dispatch` only and its sole job is gated to the exact research branch. It checks the confirmatory workflow's false-by-default authorization input, both scientific-job gates, six frozen partitions, max-parallel six, sidecar argument, runs the nine focused decision-binding unit tests, downloads the exact frozen seed-bank artifact, and calls the runner exclusively with `--preflight-only` before uploading a report. It contains no scientific execution or aggregation job.

Historical failure classification: the three previous workflow runs (`46355613529`, `46355617998`, `46355653624`) were push events and ended before jobs were instantiated; they were not valid manual-dispatch attempts and provide no technical-validation result. The exact parser error is not exposed by the available run-job endpoint, so this repair is a conservative simplification of the YAML rather than a claim that a particular syntax token was conclusively identified as the cause.

No scientific code, DGP, estimator, sidecar, seed bank, roster, thresholds, N/M/R or scientific execution workflow was modified by this repair. No manual dispatch has yet been performed. Next operation: manually dispatch this existing workflow from the Actions panel, selecting `research/c10-s-consolidation-draft`. Scientific execution remains unauthorized.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.11 Second dispatchability repair — minimal workflow_dispatch declaration (2026-11-30)

The operator reported that the technical-validation workflow remained non-launchable despite appearing in the Actions list. The existing file was therefore simplified further, in place, to remove nonessential top-level workflow metadata and use the explicit event-list form `on: [workflow_dispatch]`. The job has a single stable ID (`validate`), is restricted to `research/c10-s-consolidation-draft`, and uses only straightforward steps. The branch copy and main copy are byte-identical (blob SHA `5891bc8e6776a9df89f6c81774f065a374475443`):

- `main` commit: `4822cb123f8a583dec4fda84e36f7cfbea4e7f9e`;
- `research/c10-s-consolidation-draft` commit: `3044535c70cd7dbf016d5ca8dec38a48cb73af2f`.

The validation job remains read-only: it installs the existing hash-locked dependencies, verifies the confirmatory execution workflow's explicit false-by-default authorization and six-partition gates, runs focused decision-binding unit tests, downloads the frozen evaluation seed bank, invokes `theta_a_confirmatory_runner.py` only with `--preflight-only`, and uploads the report. The runner CLI was directly inspected and confirms that this option cannot be combined with scientific execution or aggregation flags. No worlds, assignments, calibration or confirmatory analysis are invoked.

This change is a dispatchability/syntax simplification, not a verified successful GitHub dispatch. The available GitHub connector does not expose a workflow-dispatch action; the operator must confirm whether GitHub now displays the Run workflow control and launch it manually. No claim is made that the UI issue is resolved until a manual-dispatch run creates a job. No scientific artifacts or authorization state were changed.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.12 Align technical-validation launcher with repository's established dispatch-registration pattern (2026-11-30)

The previous `workflow_dispatch`-only variants remained unavailable to the operator in the expected launch panel. Inspection of the existing working repository launcher `.github/workflows/c10-s-theta-a-preflight-launch.yml` showed the repository's established pattern: `on: [push, workflow_dispatch]`, with a harmless `register` job restricted to `push` and the actual preflight job restricted to `workflow_dispatch`. The technical-validation workflow lacked this registration pattern. It has now been aligned to it.

Updated existing file `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml` identically in both branches (blob SHA `152198b78afacd0e31dbb40cd746bdca76d1ed2e`):

- `main` commit `32b1f642116c766e853ed50d61f90d39a7e86a56`;
- `research/c10-s-consolidation-draft` commit `13486d3ea669a1a31750473f5848b368154f9b29`.

The `push` event only runs `register`, which prints a message and performs no checkout, tests, artifact download, preflight or scientific execution. The `validate` job runs only for `workflow_dispatch` on the exact research branch. It retains the hash-locked dependency install, false-by-default scientific authorization checks, six-partition roster check, focused tests, exact frozen-bank download and runner `--preflight-only` invocation.

This change is grounded in the repository's extant `c10-s-theta-a-preflight-launch.yml` pattern. It is intended to make GitHub register the workflow consistently in the Actions panel; successful manual dispatch is not yet verified. No scientific execution or assignment has been authorized or performed.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.13 Accepted bounded-reference decision propagation and final read-only preflight (2026-11-30)

The canonical main Decision Record
`DEC-C10-S-THETAA-REF-001` is the governing exception for the first five-scenario
theta_A confirmation. The scope remains exactly
`BOUNDED_SYNTHETIC_REFERENCE_CASE`: five frozen scenarios; N=738; M=2 named
fixed worlds; R=1,000 assignments per world; the existing evaluation bank;
`THETA_A_QX_GA_RCOMMON_VCONT`; B1 scalar VCONT; and primary
`IDEAL_PERFECT_COMPLETE` S3. No scenario, DGP parameter, estimator,
denominator, seed, threshold or acceptance criterion is expanded or changed.

The original evaluation seed-bank ZIP, original manifest and JSONL payload
remain byte-identical and frozen. The external
`harness/c10s_theta_a_decision_binding_v1.json` is the companion
decision-bound seed-bank manifest. It binds the canonical decision ID and
scope to the exact seed-bank artifact ID/run, ZIP/manifest/payload SHA-256
hashes and row count, source baseline, runner/DGP/world-pipeline identities,
confirmatory design and interpretation limits. This preserves the original
bank hashes rather than rewriting the frozen artifact.

The runner now propagates the complete validated binding into partition
manifests and the final result manifest. The result manifest also records the
governing decision identity/scope and explicit interpretation limits and
synthetic stipulations: deterministic D2 and the all-true joint C_dep point
mass are synthetic boundary conditions only; primary ideal S3 is a
measurement stipulation, not validation; M=2 is descriptive only; no
general Value, empirical calibration, transportability or causal
`Delta T_acc -> Delta V` claim follows. AB-06/07 remain OPEN for broader
material-system claims and are not additional requirements for this bounded
synthetic experiment.

The research implementation is pinned as follows:
- Runner commit `3e1d66e229a4ec5eaf5e94238c1f94ddc8249236`, blob
  `588aa3973510de5033832c46d01869d1c3b98844`.
- Decision-binding sidecar blob
  `053166ad0e6bd66deb5031a981c54234371ee94d`; validated sidecar SHA-256
  `f1e5b85253297afee8f169811644d4a22a51c8d8ec639688063194f5f17a49a7`.
- Result-manifest propagation regression test added to
  `test_theta_a_confirmatory_runner.py`.
- Historical AB reconciliation draft now explicitly records that its
  pre-decision conflict interpretation is superseded for this exact bounded
  run by the accepted main Decision Record.
- Harness README documents the companion-manifest and result-manifest
  provenance contract.

Read-only technical validation on research commit
`d79a107252edd89c49ef98e402c6c49327fa966e` completed as GitHub Actions Run
`46358305177` — PASS:
- 10/10 focused runner tests PASS, including result-manifest propagation,
  exact decision/seed-bank binding and drift rejection;
- false-by-default scientific authorization and six-partition workflow
  structure checks PASS;
- exact frozen evaluation seed-bank artifact downloaded and verified;
- runner `--preflight-only` PASS, reporting 10,000 rows, five scenarios,
  N=738, M=2, R=1,000 and six base-world identities;
- uploaded read-only report artifact ID `15349311892`, digest
  `sha256:16a97e58db0010c25f5a0d0420b439c1fd75eaf0b27fd6db0cb5d73bf470f0f9`.

This run executed no world generation, assignment, Analyzer/Evaluator
replication, calibration, Monte Carlo or scientific analysis. It is a
technical/preflight PASS only. The original seed bank is not regenerated or
modified. Main remains unchanged by these research implementation commits.

**Current state:** bounded design, implementation and decision/seed-bank/result
provenance reconciled; read-only technical validation and preflight PASS;
confirmatory assignment execution remains NOT AUTHORIZED. A separate explicit
scientific-execution authorization is still required.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.14 Confirmatory partition runtime and interruption-recovery correction — implementation only (2026-11-30)

After confirmatory Run `46361098929` was cancelled at the 180-minute job limit before any partition completed, the research implementation was corrected without changing the frozen estimand, DGP, seed bank, five scenarios, N=738, M=2, R=1,000, S3 primary condition, denominators, decision thresholds or interpretation limits.

**Deterministic DGP reuse:** the partition-local `ThetaACalibrationDGPFactory` cache is now passed into the complete-world materializer. Exact input fingerprints guard reuse of invariant components across R: Need_preZ truth, D2 structural deltas, D2 potential trajectories, D2 EventHistory potentials, g_A structural potentials, g_A Reach, g_A potential trajectories and g_A EventHistory potentials. R-specific assignment randomization, run identity, S3 seeds/observations, sealing, Analyzer and Evaluator remain per assignment. Cached EventHistory objects are rebound to the current run/history identity, with transition IDs recomputed under the existing canonical history-ID digest rule; the functional state path and causal provenance are preserved. Per-component build/hit counts are recorded in each partition manifest.

**Recoverable partition checkpoints:** each partition now appends replicate records incrementally, flushes/fsyncs them, and atomically updates a checkpoint manifest every 25 completed records (and after the first). The checkpoint binds the exact partition, decision sidecar, frozen seed-bank identity, source commit, committed byte length and SHA-256. A resumed run truncates any uncommitted tail and resumes only after all identities, record hashes, keys and counts validate. A changed source commit, seed bank, decision binding or partition identity is rejected. The workflow attempts to upload the latest checkpoint even when the partition step fails/cancels; an optional `resume_from_run_id` input retrieves the corresponding previous partition artifact. The six existing world-family×M partitions and max-parallel six remain unchanged.

Regression tests were added for (a) deterministic component reuse with distinct run identities and unchanged functional histories, and (b) identity-bound recovery after an interrupted partition. The workflow's main-branch copy received only the optional dispatch-input declaration needed to expose the resume field; no scientific implementation or seed-bank artifact was promoted to main.

**Status:** implementation and regression tests WRITTEN — NOT YET EXECUTED. No technical test, preflight, world generation, assignment, Analyzer/Evaluator replication, aggregation or scientific execution was performed as part of this correction. The cancelled Run `46361098929` remains incomplete and contributes no confirmatory result. The original frozen evaluation seed-bank ZIP, manifest and payload remain unchanged. No AB-06/07 requirements were added to this bounded synthetic experiment.

Next operation: obtain the specific technical-test authorization required by the current execution boundary, run the focused cache/checkpoint regressions and existing C10-S integration suite, audit exact output equivalence and workflow syntax, and only then consider a new separately authorized scientific dispatch.

scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false


## 8.13.15 Authorized technical validation of partition optimization and recovery — PASS (2026-11-30)

The user explicitly authorized technical validation of the implementation described in §8.13.14, without authorizing scientific execution. To use the established GitHub Actions execution layer, the existing integrated-suite workflow was enabled for a research-branch push as well as manual dispatch. The push-triggered event was restricted to the exact research branch; the confirmatory execution workflow's scientific jobs were separately verified as skipped.

**Final validated source commit:** `621f1428d9f0ea1c20d2faaeb1c73a4ab7737b07`.

**Integrated EP-02 suite — Run `46404762285`: PASS.** The exact existing seventeen-module allowlist completed in primary and clean replay:
- Primary: 347/347 tests PASS (35.085 s).
- Replay: 347/347 tests PASS (34.925 s).
- Source materializations were byte-identical; exact compile allowlist passed; generated bytecode was removed and absent at both execution boundaries.
- The new regression `test_confirmatory_factory_reuses_static_dgp_components_across_r_with_run_identity_rebinding` passed, as did the checkpoint-resume regression `test_partition_checkpoint_resumes_only_identity_matched_committed_records`.
- Payload artifact ID `15371503405`, digest `sha256:aad92d5f3d4464b72077a58257401c8c47b3c468eaa07ee35b5fbe64119f7801`.
- Manifest artifact ID `15371153684`, digest `sha256:5a76a6f219e485e3c877930638fa73772c2a17590eef76b279d025eff22b2edb`.

**Confirmatory workflow technical validation — Run `46404762305`: PASS.**
- actionlint validated `.github/workflows/c10-s-theta-a-confirmatory-execution.yml`.
- False-by-default scientific authorization, both explicit execution gates, six partitions and max-parallel six passed static assertions.
- Runner-focused suite: 11/11 tests PASS, including decision binding and interruption recovery.
- Exact frozen evaluation seed bank downloaded and verified; read-only preflight PASS with 10,000 rows and the frozen five-scenario N=738/M=2/R=1,000 design.
- Preflight explicitly reports `execution_performed=false`.
- Report artifact ID `15371063670`, digest `sha256:c99fee2928ab4875ba0a92dd88dfd325196a2e038130ed14bb4225826839f5eb`.

**Scientific-execution guard verification — Run `46404762414`:** push event completed only the registration job; the six partition jobs and aggregation job were both `skipped`. No world generation, assignment replication, Analyzer/Evaluator execution, calibration, Monte Carlo or confirmatory analysis occurred.

Two intermediate technical runs exposed stale sidecar implementation identities after the DGP/runner optimization. The sidecar and runner's expected DGP/world-pipeline blob identities were reconciled to the exact final code blobs before the passing runs above. The original frozen evaluation seed-bank ZIP, manifest and JSONL hashes remain unchanged.

**Disposition:** deterministic component reuse, identity-bound checkpoint recovery, integrated test compatibility, workflow syntax and decision-bound read-only preflight are TECHNICALLY VALIDATED for the exact research commit above. This does not demonstrate a runtime reduction for the full N=738/M=2/R=1,000 confirmatory workload; the performance benefit is supported by component-level reuse regression and must be measured in the authorized scientific run. The cancelled Run `46361098929` remains incomplete and contributes no confirmatory evidence.

The user's authorization in this operation was limited to technical validation. The separate scientific-execution authorization previously granted remains distinct and is still required for the actual confirmatory run; this technical validation does not consume, substitute for, or broaden that authorization. No AB-06/07 requirements were introduced.

technical_test_execution_authorized=true — consumed by Runs `46404762285` and `46404762305` only.  
scientific_execution=false  
execution_authorized=false  
seed_bank_regeneration_authorized=false
